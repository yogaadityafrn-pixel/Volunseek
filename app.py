import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename

app = Flask(__name__)

# --- KONFIGURASI ---
app.secret_key = 'kuncirahasia123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:@localhost/volunseek_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Konfigurasi Upload CV
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

db = SQLAlchemy(app)

# --- MODEL DATABASE ---
class Lowongan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    judul = db.Column(db.String(100), nullable=False)
    posisi = db.Column(db.String(100), nullable=False)
    organisasi = db.Column(db.String(100), nullable=False)
    lokasi = db.Column(db.String(50), nullable=False)
    kategori = db.Column(db.String(50), nullable=False)
    deskripsi = db.Column(db.Text, nullable=True)
    pendaftar = db.relationship('Pendaftar', backref='lowongan', lazy=True, cascade="all, delete")

class Pendaftar(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    lowongan_id = db.Column(db.Integer, db.ForeignKey('lowongan.id'), nullable=False)
    nama = db.Column(db.String(100), nullable=False)
    whatsapp = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    lokasi_user = db.Column(db.String(100), nullable=False)
    pendidikan = db.Column(db.String(100), nullable=False)
    jurusan = db.Column(db.String(100), nullable=False)
    pengalaman = db.Column(db.String(50), nullable=False)
    cv_file = db.Column(db.String(200), nullable=False)
    status = db.Column(db.String(20), default='Pending')

# ================= RUTE WEBSITE =================

@app.route('/')
@app.route('/user')
def user_view():
    keyword = request.args.get('q')
    if keyword:
        search = f"%{keyword}%"
        data = Lowongan.query.filter(Lowongan.judul.like(search) | Lowongan.posisi.like(search) | Lowongan.organisasi.like(search)).all()
    else:
        data = Lowongan.query.order_by(Lowongan.id.desc()).all()
    return render_template('index.html', lowongan_list=data, mode='user')

@app.route('/recruiter')
def recruiter_view():
    if 'sudah_login' not in session: return redirect(url_for('login'))
    keyword = request.args.get('q')
    if keyword:
        search = f"%{keyword}%"
        data = Lowongan.query.filter(Lowongan.judul.like(search) | Lowongan.posisi.like(search) | Lowongan.organisasi.like(search)).all()
    else:
        data = Lowongan.query.order_by(Lowongan.id.desc()).all()
    return render_template('index.html', lowongan_list=data, mode='recruiter')

@app.route('/detail/<int:id>')
def detail_lowongan(id):
    lowongan = Lowongan.query.get_or_404(id)
    mode = 'recruiter' if 'sudah_login' in session else 'user'
    return render_template('detail.html', lowongan=lowongan, mode=mode)

# --- STATUS LAMARAN OTOMATIS (LOGIKA BARU) ---
@app.route('/status')
def cek_status():
    # Cek apakah user punya 'email_pelamar' di session (ingatan browser)
    email_tersimpan = session.get('email_pelamar')
    riwayat_lamaran = []

    if email_tersimpan:
        # Kalau ada, langsung cari datanya
        riwayat_lamaran = Pendaftar.query.filter_by(email=email_tersimpan).order_by(Pendaftar.id.desc()).all()
    
    # Tampilkan halaman (kirim data email & list lamaran)
    return render_template('status.html', lamaran=riwayat_lamaran, email_input=email_tersimpan)

# --- PROSES LAMARAN (UPDATE: SIMPAN EMAIL KE SESSION) ---
@app.route('/apply/<int:id>', methods=['POST'])
def apply_process(id):
    file_cv = request.files['cv']
    filename_cv = secure_filename(file_cv.filename)
    file_cv.save(os.path.join(app.config['UPLOAD_FOLDER'], filename_cv))

    # Ambil email dari form
    email_user = request.form['email']

    # SIMPAN EMAIL KE SESSION (Supaya halaman Status tau ini siapa)
    session['email_pelamar'] = email_user 

    pelamar_baru = Pendaftar(
        lowongan_id=id,
        nama=request.form['nama'],
        whatsapp=request.form['whatsapp'],
        email=email_user,
        lokasi_user=request.form['lokasi'],
        pendidikan=request.form['pendidikan'],
        jurusan=request.form['jurusan'],
        pengalaman=request.form['pengalaman'],
        cv_file=filename_cv,
        status='Pending'
    )
    db.session.add(pelamar_baru)
    db.session.commit()
    
    flash('Lamaran berhasil dikirim! Cek menu "Status Lamaran" untuk update.', 'success')
    return redirect(url_for('detail_lowongan', id=id))

# --- RUTE LAINNYA ---
@app.route('/update_status/<int:id>/<string:status_baru>')
def update_status(id, status_baru):
    if 'sudah_login' not in session: return redirect(url_for('login'))
    pelamar = Pendaftar.query.get_or_404(id)
    pelamar.status = status_baru
    db.session.commit()
    flash(f'Status pelamar berhasil diubah menjadi {status_baru}', 'success')
    return redirect(url_for('detail_lowongan', id=pelamar.lowongan_id))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if request.form['username'] == 'admin' and request.form['password'] == 'admin123':
            session['sudah_login'] = True
            return redirect(url_for('recruiter_view'))
        else:
             flash('Username atau Password salah!', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('sudah_login', None)
    return redirect(url_for('user_view'))

@app.route('/tambah', methods=['GET', 'POST'])
def tambah_data():
    if 'sudah_login' not in session: return redirect(url_for('login'))
    if request.method == 'POST':
        item = Lowongan(
            judul=request.form['judul'], organisasi=request.form['organisasi'],
            posisi=request.form['posisi'], lokasi=request.form['lokasi'],
            kategori=request.form['kategori'], deskripsi=request.form['deskripsi']
        )
        db.session.add(item)
        db.session.commit()
        return redirect(url_for('recruiter_view'))
    return render_template('tambah.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_data(id):
    if 'sudah_login' not in session: return redirect(url_for('login'))
    item = Lowongan.query.get_or_404(id)
    if request.method == 'POST':
        item.judul = request.form['judul']
        item.organisasi = request.form['organisasi']
        item.posisi = request.form['posisi']
        item.lokasi = request.form['lokasi']
        item.kategori = request.form['kategori']
        item.deskripsi = request.form['deskripsi']
        db.session.commit()
        return redirect(url_for('recruiter_view'))
    return render_template('edit.html', lowongan=item)

@app.route('/hapus/<int:id>')
def hapus_data(id):
    if 'sudah_login' not in session: return redirect(url_for('login'))
    item = Lowongan.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    return redirect(url_for('recruiter_view'))

# --- RUTE RESET SESI USER (Jaga-jaga kalau mau ganti email) ---
@app.route('/reset_session')
def reset_session():
    session.pop('email_pelamar', None)
    return redirect(url_for('cek_status'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)