import datetime
from pyramid.view import view_config
from ..models import Mahasiswa


# 1. READ ALL: Menampilkan daftar seluruh mahasiswa
@view_config(route_name='mahasiswa_list', renderer='json')
def mahasiswa_list(request):
    dbsession = request.dbsession
    mahasiswas = dbsession.query(Mahasiswa).order_by(Mahasiswa.id.asc()).all()
    return {'mahasiswas': [m.to_dict() for m in mahasiswas]}


# 2. READ ONE: Menampilkan detail satu mahasiswa berdasarkan ID
@view_config(route_name='mahasiswa_detail', renderer='json')
def mahasiswa_detail(request):
    dbsession = request.dbsession
    try:
        mahasiswa_id = int(request.matchdict['id'])
    except ValueError:
        request.response.status = 400
        return {'error': 'ID harus berupa angka'}

    mahasiswa = dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()
    if mahasiswa is None:
        request.response.status = 404
        return {'error': f'Mahasiswa dengan ID {mahasiswa_id} tidak ditemukan'}

    return {'mahasiswa': mahasiswa.to_dict()}


# 3. CREATE: Menambahkan data mahasiswa baru
@view_config(route_name='mahasiswa_add', request_method='POST', renderer='json')
def mahasiswa_add(request):
    try:
        json_data = request.json_body

        required_fields = ['nim', 'nama', 'jurusan']
        for field in required_fields:
            if field not in json_data or not json_data[field]:
                request.response.status = 400
                return {'error': f'Field {field} wajib diisi!'}

        tanggal_lahir = None
        if 'tanggal_lahir' in json_data and json_data['tanggal_lahir']:
            try:
                tanggal_lahir = datetime.datetime.fromisoformat(json_data['tanggal_lahir']).date()
            except ValueError:
                request.response.status = 400
                return {'error': 'Format tanggal lahir tidak valid. Gunakan format YYYY-MM-DD'}

        mahasiswa = Mahasiswa(
            nim=json_data['nim'],
            nama=json_data['nama'],
            jurusan=json_data['jurusan'],
            tanggal_lahir=tanggal_lahir,
            alamat=json_data.get('alamat')
        )

        dbsession = request.dbsession
        dbsession.add(mahasiswa)
        dbsession.flush()

        return {'success': True, 'mahasiswa': mahasiswa.to_dict()}

    except Exception as e:
        request.response.status = 400
        return {'error': str(e)}


# 4. UPDATE: Mengubah data mahasiswa yang sudah ada
@view_config(route_name='mahasiswa_update', request_method='PUT', renderer='json')
def mahasiswa_update(request):
    dbsession = request.dbsession
    try:
        mahasiswa_id = int(request.matchdict['id'])
    except ValueError:
        request.response.status = 400
        return {'error': 'ID harus berupa angka'}

    mahasiswa = dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()
    if mahasiswa is None:
        request.response.status = 404
        return {'error': f'Mahasiswa dengan ID {mahasiswa_id} tidak ditemukan'}

    try:
        json_data = request.json_body

        if 'nim' in json_data:
            mahasiswa.nim = json_data['nim']
        if 'nama' in json_data:
            mahasiswa.nama = json_data['nama']
        if 'jurusan' in json_data:
            mahasiswa.jurusan = json_data['jurusan']
        if 'alamat' in json_data:
            mahasiswa.alamat = json_data['alamat']

        if 'tanggal_lahir' in json_data:
            if json_data['tanggal_lahir']:
                try:
                    mahasiswa.tanggal_lahir = datetime.datetime.fromisoformat(json_data['tanggal_lahir']).date()
                except ValueError:
                    request.response.status = 400
                    return {'error': 'Format tanggal lahir tidak valid. Gunakan format YYYY-MM-DD'}
            else:
                mahasiswa.tanggal_lahir = None

        return {'success': True, 'mahasiswa': mahasiswa.to_dict()}

    except Exception as e:
        request.response.status = 400
        return {'error': str(e)}


# 5. DELETE: Menghapus data mahasiswa
@view_config(route_name='mahasiswa_delete', request_method='DELETE', renderer='json')
def mahasiswa_delete(request):
    dbsession = request.dbsession
    try:
        mahasiswa_id = int(request.matchdict['id'])
    except ValueError:
        request.response.status = 400
        return {'error': 'ID harus berupa angka'}

    mahasiswa = dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()
    if mahasiswa is None:
        request.response.status = 404
        return {'error': f'Mahasiswa dengan ID {mahasiswa_id} tidak ditemukan'}

    dbsession.delete(mahasiswa)

    return {'success': True, 'message': f'Mahasiswa dengan ID {mahasiswa_id} berhasil dihapus'}