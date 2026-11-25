from pyramid.view import view_config

from ..models import Matakuliah

REQUIRED_FIELDS = ["kode_mk", "nama_mk", "sks", "semester"]


def _parse_id(request):
    """Ambil id dari URL. Kembalikan None jika bukan angka."""
    try:
        return int(request.matchdict["id"])
    except ValueError:
        return None


def _is_positive_int(value):
    """True jika value bilangan bulat > 0 (tipe boolean ditolak)."""
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def _get_json_dict(request):
    """Ambil body JSON berupa objek. Kembalikan None jika tidak valid."""
    try:
        data = request.json_body
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


def _validate(json_data, partial=False):
    """Validasi payload. Kembalikan pesan error (str) atau None jika valid."""
    if not partial:
        for field in REQUIRED_FIELDS:
            if field not in json_data or json_data[field] in (None, ""):
                return f"Field {field} wajib diisi!"
    for field in ("kode_mk", "nama_mk"):
        if field in json_data and (
            not isinstance(json_data[field], str) or not json_data[field].strip()
        ):
            return f"Field {field} harus berupa teks yang tidak kosong"
    for field in ("sks", "semester"):
        if field in json_data and not _is_positive_int(json_data[field]):
            return f"Field {field} harus berupa bilangan bulat lebih dari 0"
    return None


# 1. READ ALL: Menampilkan daftar seluruh mata kuliah
@view_config(route_name="matakuliah_list", renderer="json")
def matakuliah_list(request):
    items = request.dbsession.query(Matakuliah).order_by(Matakuliah.id.asc()).all()
    return {"matakuliahs": [m.to_dict() for m in items]}


# 2. READ ONE: Menampilkan detail satu mata kuliah berdasarkan ID
@view_config(route_name="matakuliah_detail", renderer="json")
def matakuliah_detail(request):
    mk_id = _parse_id(request)
    if mk_id is None:
        request.response.status = 400
        return {"error": "ID harus berupa angka"}

    mk = request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if mk is None:
        request.response.status = 404
        return {"error": f"Matakuliah dengan ID {mk_id} tidak ditemukan"}

    return {"matakuliah": mk.to_dict()}


# 3. CREATE: Menambahkan mata kuliah baru
@view_config(route_name="matakuliah_add", request_method="POST", renderer="json")
def matakuliah_add(request):
    json_data = _get_json_dict(request)
    if json_data is None:
        request.response.status = 400
        return {"error": "Body harus berupa objek JSON yang valid"}

    error = _validate(json_data)
    if error:
        request.response.status = 400
        return {"error": error}

    dbsession = request.dbsession
    kode = json_data["kode_mk"].strip()
    if dbsession.query(Matakuliah).filter_by(kode_mk=kode).first():
        request.response.status = 400
        return {"error": f"kode_mk {kode} sudah terdaftar"}

    mk = Matakuliah(
        kode_mk=kode,
        nama_mk=json_data["nama_mk"].strip(),
        sks=json_data["sks"],
        semester=json_data["semester"],
    )
    dbsession.add(mk)
    # flush agar INSERT dieksekusi dan id autoincrement langsung terisi
    dbsession.flush()

    return {"success": True, "matakuliah": mk.to_dict()}


# 4. UPDATE: Mengubah data mata kuliah yang sudah ada
@view_config(route_name="matakuliah_update", request_method="PUT", renderer="json")
def matakuliah_update(request):
    mk_id = _parse_id(request)
    if mk_id is None:
        request.response.status = 400
        return {"error": "ID harus berupa angka"}

    dbsession = request.dbsession
    mk = dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if mk is None:
        request.response.status = 404
        return {"error": f"Matakuliah dengan ID {mk_id} tidak ditemukan"}

    json_data = _get_json_dict(request)
    if json_data is None:
        request.response.status = 400
        return {"error": "Body harus berupa objek JSON yang valid"}

    # Validasi SEMUA field dulu, baru objek diubah (hindari perubahan setengah jalan)
    error = _validate(json_data, partial=True)
    if error:
        request.response.status = 400
        return {"error": error}

    if "kode_mk" in json_data:
        kode = json_data["kode_mk"].strip()
        bentrok = (
            dbsession.query(Matakuliah)
            .filter(Matakuliah.kode_mk == kode, Matakuliah.id != mk_id)
            .first()
        )
        if bentrok:
            request.response.status = 400
            return {"error": f"kode_mk {kode} sudah dipakai mata kuliah lain"}
        mk.kode_mk = kode
    if "nama_mk" in json_data:
        mk.nama_mk = json_data["nama_mk"].strip()
    if "sks" in json_data:
        mk.sks = json_data["sks"]
    if "semester" in json_data:
        mk.semester = json_data["semester"]

    return {"success": True, "matakuliah": mk.to_dict()}


# 5. DELETE: Menghapus mata kuliah
@view_config(route_name="matakuliah_delete", request_method="DELETE", renderer="json")
def matakuliah_delete(request):
    mk_id = _parse_id(request)
    if mk_id is None:
        request.response.status = 400
        return {"error": "ID harus berupa angka"}

    dbsession = request.dbsession
    mk = dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if mk is None:
        request.response.status = 404
        return {"error": f"Matakuliah dengan ID {mk_id} tidak ditemukan"}

    dbsession.delete(mk)
    return {"success": True, "message": f"Matakuliah dengan ID {mk_id} berhasil dihapus"}
