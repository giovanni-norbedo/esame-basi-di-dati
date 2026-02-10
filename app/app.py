from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector
import random
import string
import datetime


app = Flask(__name__)
app.secret_key = 'proggettobasi2025'


DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'pass',
    'database': 'nba_tickets'
}


def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)


otp_store = {}

@app.route('/registrazione', methods=['GET', 'POST'])
def registrazione():
    if request.method == 'POST':
        email = request.form['email']
        nome = request.form['nome']
        cognome = request.form['cognome']
        telefono = request.form['telefono']
        # Verifoca se utente già esiste
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT utente_id FROM Utente WHERE email=%s', (email,))
        if cursor.fetchone():
            cursor.close()
            conn.close()
            return render_template('registrazione.html', message='Email già registrata')
        # Salva utente 
        cursor.execute('INSERT INTO Utente (email, nome, cognome, telefono) VALUES (%s, %s, %s, %s)',
                       (email, nome, cognome, telefono))
        conn.commit()
        cursor.close()
        conn.close()
        # Genera OTP
        otp = ''.join(random.choices(string.digits, k=6))
        otp_store[email] = (otp, datetime.datetime.now() + datetime.timedelta(minutes=5))
        session['pending_user'] = email
        flash(f"Il tuo codice OTP è: {otp}")  # In reale, invia via email/SMS
        return redirect(url_for('verifica_otp', tipo='registrazione'))
    return render_template('registrazione.html')

# --- LOGIN ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        identificativo = request.form['identificativo']
        # Cerca utente per email o telefono
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM Utente WHERE email=%s OR telefono=%s', (identificativo, identificativo))
        utente = cursor.fetchone()
        cursor.close()
        conn.close()
        if not utente:
            return render_template('login.html', message='Utente non trovato')
        # Genera OTP
        otp = ''.join(random.choices(string.digits, k=6))
        otp_store[utente['email']] = (otp, datetime.datetime.now() + datetime.timedelta(minutes=5))
        session['pending_user'] = utente['email']
        flash(f"Il tuo codice OTP è: {otp}")
        return redirect(url_for('verifica_otp', tipo='login'))
    return render_template('login.html')

# --- VERIFICA OTP ---
@app.route('/verifica_otp/<tipo>', methods=['GET', 'POST'])
def verifica_otp(tipo):
    email = session.get('pending_user')
    if not email:
        return redirect(url_for('login'))
    if request.method == 'POST':
        otp_inserito = request.form['otp']
        otp_dato = otp_store.get(email)
        if otp_dato and otp_dato[0] == otp_inserito and otp_dato[1] > datetime.datetime.now():
            session['user'] = email
            otp_store.pop(email, None)
            session.pop('pending_user', None)
            return redirect(url_for('partite'))
        else:
            return render_template('otp.html', message='OTP non valido o scaduto')
    return render_template('otp.html')

# --- LOGOUT ---
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# --- VISUALIZZA PARTITE ---
@app.route('/partite')
def partite():
    if 'user' not in session:
        return redirect(url_for('login'))
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT p.partita_id, p.timestamp, s.nome AS stadio, p.durata_minuti
        FROM Partita p
        JOIN Stadio s ON p.stadio_id = s.stadio_id
        ORDER BY p.timestamp DESC
    ''')
    partite = cursor.fetchall()
    # Squadre e spettacoli per ogni partita
    for partita in partite:
        cursor.execute('''
            SELECT sq.nome, ps.ruolo FROM Partita_Squadra ps
            JOIN Squadra sq ON ps.squadra_id = sq.squadra_id
            WHERE ps.partita_id = %s
            ORDER BY ps.ruolo
        ''', (partita['partita_id'],))
        squadre = cursor.fetchall()
        partita['squadre'] = ' vs '.join([f"{s['nome']} ({s['ruolo']})" for s in squadre])
        partita['data'] = partita['timestamp'].strftime('%d/%m/%Y %H:%M')
        # Spettacoli
        cursor.execute('''
            SELECT nome, tipo, timestamp FROM Spettacolo WHERE partita_id = %s
        ''', (partita['partita_id'],))
        spettacoli = cursor.fetchall()
        for sp in spettacoli:
            sp['data'] = sp['timestamp'].strftime('%d/%m/%Y %H:%M')
        partita['spettacoli'] = spettacoli
        
        cursor.execute('''
            SELECT COUNT(*) as disponibili FROM Biglietto b
            WHERE b.partita_id = %s AND NOT EXISTS (
                SELECT 1 FROM Acquisto_Biglietto ab
                JOIN Acquisto a ON ab.acquisto_id = a.acquisto_id
                WHERE ab.biglietto_id = b.biglietto_id
            )
        ''', (partita['partita_id'],))
        partita['disponibile'] = cursor.fetchone()['disponibili'] > 0
    cursor.close()
    conn.close()
    return render_template('partite.html', partite=partite)

# --- COMPRA BIGLIETTI ---
@app.route('/compra/<int:partita_id>', methods=['GET', 'POST'])
def compra(partita_id):
    if 'user' not in session:
        return redirect(url_for('login'))
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    # Info partita
    cursor.execute('''
        SELECT p.partita_id, s.nome AS stadio, p.timestamp
        FROM Partita p JOIN Stadio s ON p.stadio_id = s.stadio_id
        WHERE p.partita_id = %s
    ''', (partita_id,))
    partita = cursor.fetchone()
    # Squadre
    cursor.execute('''
        SELECT sq.nome, ps.ruolo FROM Partita_Squadra ps
        JOIN Squadra sq ON ps.squadra_id = sq.squadra_id
        WHERE ps.partita_id = %s
        ORDER BY ps.ruolo
    ''', (partita_id,))
    squadre = cursor.fetchall()
    partita['squadre'] = ' vs '.join([f"{s['nome']} ({s['ruolo']})" for s in squadre])
    # biglietti disponibili
    cursor.execute('''
        SELECT b.biglietto_id, b.settore, b.posto, b.prezzo,
        NOT EXISTS (
            SELECT 1 FROM Acquisto_Biglietto ab
            JOIN Acquisto a ON ab.acquisto_id = a.acquisto_id
            WHERE ab.biglietto_id = b.biglietto_id
        ) AS disponibile
        FROM Biglietto b
        WHERE b.partita_id = %s
        ORDER BY b.settore, b.posto
    ''', (partita_id,))
    biglietti = cursor.fetchall()
    almeno_uno_disponibile = any(b['disponibile'] for b in biglietti)
    # Recupera utente
    cursor.execute('SELECT utente_id FROM Utente WHERE email=%s', (session['user'],))
    utente = cursor.fetchone()
    if request.method == 'POST':
        selezionati = request.form.getlist('biglietti')
        metodo = request.form.get('metodo')
        if not selezionati:
            return render_template('compra.html', partita=partita, biglietti=biglietti, almeno_uno_disponibile=almeno_uno_disponibile, message='Seleziona almeno un biglietto')
        if not metodo:
            return render_template('compra.html', partita=partita, biglietti=biglietti, almeno_uno_disponibile=almeno_uno_disponibile, message='Seleziona un metodo di pagamento')
        # Crea acquisto
        totale = sum([b['prezzo'] for b in biglietti if str(b['biglietto_id']) in selezionati])
        cursor.execute('''INSERT INTO Acquisto (utente_id, metodo, importo, timestamp) VALUES (%s, %s, %s, %s)''',
                       (utente['utente_id'], metodo, totale, datetime.datetime.now()))
        acquisto_id = cursor.lastrowid
        for bid in selezionati:
            cursor.execute('INSERT INTO Acquisto_Biglietto (acquisto_id, biglietto_id) VALUES (%s, %s)', (acquisto_id, bid))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('miei_biglietti'))
    cursor.close()
    conn.close()
    return render_template('compra.html', partita=partita, biglietti=biglietti, almeno_uno_disponibile=almeno_uno_disponibile)

# --- I MIEI BIGLIETTI ---
@app.route('/miei_biglietti')
def miei_biglietti():
    if 'user' not in session:
        return redirect(url_for('login'))
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT utente_id FROM Utente WHERE email=%s', (session['user'],))
    utente_id = cursor.fetchone()['utente_id']
    cursor.execute('''
        SELECT b.settore, b.posto, b.prezzo, p.timestamp, s.nome AS stadio, p.partita_id
        FROM Acquisto a
        JOIN Acquisto_Biglietto ab ON a.acquisto_id = ab.acquisto_id
        JOIN Biglietto b ON ab.biglietto_id = b.biglietto_id
        JOIN Partita p ON b.partita_id = p.partita_id
        JOIN Stadio s ON p.stadio_id = s.stadio_id
        WHERE a.utente_id = %s
        ORDER BY p.timestamp DESC
    ''', (utente_id,))
    biglietti = cursor.fetchall()
    for b in biglietti:
        # Squadre
        cursor.execute('''SELECT sq.nome, ps.ruolo FROM Partita_Squadra ps JOIN Squadra sq ON ps.squadra_id = sq.squadra_id WHERE ps.partita_id = %s ORDER BY ps.ruolo''', (b['partita_id'],))
        squadre = cursor.fetchall()
        b['squadre'] = ' vs '.join([f"{s['nome']} ({s['ruolo']})" for s in squadre])
        b['data'] = b['timestamp'].strftime('%d/%m/%Y %H:%M')
    cursor.close()
    conn.close()
    return render_template('miei_biglietti.html', biglietti=biglietti)

# --- HOME ---
@app.route('/')
def home():
    return render_template('home.html')

# --- ADMIN ---
@app.route('/admin')
def admin():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    # Utenti
    cursor.execute('SELECT utente_id, email, nome, cognome, telefono FROM Utente')
    utenti = cursor.fetchall()
    # Squadre
    cursor.execute('SELECT squadra_id, nome, logo_url, allenatore FROM Squadra')
    squadre = cursor.fetchall()
    # Stadi
    cursor.execute('SELECT stadio_id, nome, indirizzo, capacita FROM Stadio')
    stadi = cursor.fetchall()
    # Giocatori (con nome squadra)
    cursor.execute('''
        SELECT g.giocatore_id, g.nome, g.cognome, g.ruolo, g.numero_maglia, s.nome AS squadra_nome
        FROM Giocatore g JOIN Squadra s ON g.squadra_id = s.squadra_id
        ORDER BY s.nome, g.numero_maglia
    ''')
    giocatori = cursor.fetchall()
    # Spettacoli
    cursor.execute('SELECT spettacolo_id, partita_id, nome, tipo, timestamp, durata_minuti FROM Spettacolo')
    spettacoli = cursor.fetchall()
    # Partite (aggiungo squadre per ogni partita)
    cursor.execute('''
        SELECT p.partita_id, p.timestamp, s.nome AS stadio
        FROM Partita p JOIN Stadio s ON p.stadio_id = s.stadio_id
        ORDER BY p.timestamp DESC
    ''')
    partite = cursor.fetchall()
    for p in partite:
        cursor.execute('''
            SELECT sq.nome, ps.ruolo FROM Partita_Squadra ps
            JOIN Squadra sq ON ps.squadra_id = sq.squadra_id
            WHERE ps.partita_id = %s
            ORDER BY ps.ruolo
        ''', (p['partita_id'],))
        squadre_p = cursor.fetchall()
        p['squadre'] = ' vs '.join([f"{s['nome']} ({s['ruolo']})" for s in squadre_p]) if squadre_p else None
    # Biglietti
    cursor.execute('''
        SELECT b.biglietto_id, b.partita_id, b.settore, b.posto, b.prezzo,
        NOT EXISTS (
            SELECT 1 FROM Acquisto_Biglietto ab
            WHERE ab.biglietto_id = b.biglietto_id
        ) AS disponibile
        FROM Biglietto b
        ORDER BY b.partita_id, b.settore, b.posto
    ''')
    biglietti = cursor.fetchall()
    # Acquisti
    cursor.execute('''
        SELECT a.acquisto_id, u.email, a.importo, a.metodo, a.timestamp
        FROM Acquisto a JOIN Utente u ON a.utente_id = u.utente_id
        ORDER BY a.timestamp DESC
    ''')
    acquisti = cursor.fetchall()
    # Acquisti dettagliati dalla view
    cursor.execute('SELECT * FROM acquisti_dettagliati ORDER BY data_acquisto DESC')
    acquisti_dettagliati = cursor.fetchall()
    # Acquisto_Biglietto
    cursor.execute('''
        SELECT ab.acquisto_id, ab.biglietto_id FROM Acquisto_Biglietto ab
    ''')
    acquisto_biglietto = cursor.fetchall()
    # Acquisto_Biglietto dettagliato
    cursor.execute('''
        SELECT ab.acquisto_id, ab.biglietto_id, u.email, a.timestamp as data_acquisto, 
               b.settore, b.posto, p.partita_id,
               CONCAT(GROUP_CONCAT(sq.nome ORDER BY ps.ruolo SEPARATOR ' vs '), ' (', DATE_FORMAT(p.timestamp, '%d/%m/%Y %H:%i'), ')') as partita
        FROM Acquisto_Biglietto ab
        JOIN Acquisto a ON ab.acquisto_id = a.acquisto_id
        JOIN Utente u ON a.utente_id = u.utente_id
        JOIN Biglietto b ON ab.biglietto_id = b.biglietto_id
        JOIN Partita p ON b.partita_id = p.partita_id
        JOIN Partita_Squadra ps ON p.partita_id = ps.partita_id
        JOIN Squadra sq ON ps.squadra_id = sq.squadra_id
        GROUP BY ab.acquisto_id, ab.biglietto_id
        ORDER BY a.timestamp DESC
    ''')
    acquisto_biglietto_dettaglio = []
    for row in cursor.fetchall():
        acquisto_biglietto_dettaglio.append({
            'acquisto_id': row['acquisto_id'],
            'biglietto_id': row['biglietto_id'],
            'email': row['email'],
            'data_acquisto': row['data_acquisto'].strftime('%d/%m/%Y %H:%M'),
            'settore': row['settore'],
            'posto': row['posto'],
            'partita': row['partita']
        })
    # Raggruppo biglietti per acquisto
    acquisti_biglietti_raggruppato = []
    by_acquisto = {}
    for ab in acquisto_biglietto_dettaglio:
        aid = ab['acquisto_id']
        if aid not in by_acquisto:
            by_acquisto[aid] = {
                'acquisto_id': aid,
                'email': ab['email'],
                'data_acquisto': ab['data_acquisto'],
                'biglietti': []
            }
        by_acquisto[aid]['biglietti'].append({
            'biglietto_id': ab['biglietto_id'],
            'partita': ab['partita'],
            'settore': ab['settore'],
            'posto': ab['posto']
        })
    acquisti_biglietti_raggruppato = list(by_acquisto.values())
    cursor.close()
    conn.close()
    return render_template('admin.html', utenti=utenti, squadre=squadre, stadi=stadi, giocatori=giocatori, spettacoli=spettacoli, partite=partite, biglietti=biglietti, acquisti=acquisti, acquisto_biglietto=acquisto_biglietto, acquisto_biglietto_dettaglio=acquisto_biglietto_dettaglio, acquisti_biglietti_raggruppato=acquisti_biglietti_raggruppato, acquisti_dettagliati=acquisti_dettagliati)

# Avvio dell'applicazione Flask
if __name__ == '__main__':
    app.run(debug=True) 