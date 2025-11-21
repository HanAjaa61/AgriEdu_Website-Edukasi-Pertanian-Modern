from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv

load_dotenv()
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

app = Flask(__name__)
CORS(app)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "API Prediksi Tanam Aktif"}), 200

# DATA TANAMAN
TANAMAN_DATA = {
    "Padi": {"curah_hujan": 1500, "suhu": 25, "kelembapan": 80,
             "jenis_tanah": ["Alluvial", "Latosol", "Gambut"]},
    "Jagung": {"curah_hujan": 600, "suhu": 24, "kelembapan": 70,
               "jenis_tanah": ["Latosol", "Regosol", "Andosol"]},
    "Kedelai": {"curah_hujan": 700, "suhu": 26, "kelembapan": 65,
                "jenis_tanah": ["Latosol", "Andosol", "Grumusol"]},
    "Kentang": {"curah_hujan": 800, "suhu": 18, "kelembapan": 70,
                "jenis_tanah": ["Andosol", "Latosol", "Podsolik Merah Kuning"]},
    "Pepaya": {"curah_hujan": 1500, "suhu": 26, "kelembapan": 75,
               "jenis_tanah": ["Alluvial", "Latosol"]}
}

@app.route("/prediksi_tanam", methods=["POST"])
def prediksi_tanam():
    try:
        data = request.get_json()
        tanaman = data.get("tanaman")
        lokasi = data.get("lokasi")
        tanah = data.get("tanah")
        tanggal = data.get("tanggal")

        if not tanaman or not lokasi or not tanah:
            return jsonify({"error": "Data tidak lengkap"}), 400

        # CEK API KEY
        if not OPENWEATHER_API_KEY:
            return jsonify({"error": "API key OpenWeather tidak ditemukan"}), 500

        # REQUEST OPENWEATHER
        weather_url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": lokasi,
            "appid": OPENWEATHER_API_KEY,
            "units": "metric"
        }

        r = requests.get(weather_url, params=params)

        if r.status_code != 200:
            return jsonify({"error": "Lokasi tidak ditemukan"}), 400

        weather = r.json()

        suhu = weather["main"]["temp"]
        kelembapan = weather["main"]["humidity"]
        curah_hujan = weather.get("rain", {}).get("1h", 0) * 24 * 30  # mm/bln

        # CEK TANAMAN
        ideal = TANAMAN_DATA.get(tanaman)
        if not ideal:
            return jsonify({"error": f"Data tanaman '{tanaman}' belum tersedia"}), 400

        # PENILAIAN
        saran_list = []
        score = 0

        def cek(label, actual, ideal_val, toleransi, unit=""):
            nonlocal score
            diff = abs(actual - ideal_val)
            if diff <= toleransi:
                score += 20
                return {"label": label, "actual": actual, "status": "Optimal"}
            else:
                if actual < ideal_val:
                    saran_list.append(f"{label} terlalu rendah ({actual}{unit})")
                else:
                    saran_list.append(f"{label} terlalu tinggi ({actual}{unit})")
                return {"label": label, "actual": actual, "status": "Tidak optimal"}

        faktor = []
        faktor.append(cek("pH Tanah", ph, ideal["ph"], 0.5))
        faktor.append(cek("Curah Hujan", curah_hujan, ideal["curah_hujan"], ideal["curah_hujan"] * 0.2, " mm"))
        faktor.append(cek("Suhu", suhu, ideal["suhu"], 2, "°C"))
        faktor.append(cek("Kelembapan", kelembapan, ideal["kelembapan"], 10, "%"))

        # CEK TANAH
        if tanah in ideal["jenis_tanah"]:
            score += 20
            faktor.append({"label": "Jenis Tanah", "actual": tanah, "status": "Optimal"})
        else:
            faktor.append({"label": "Jenis Tanah", "actual": tanah, "status": "Tidak cocok"})
            saran_list.append(f"Tanah '{tanah}' kurang cocok untuk {tanaman}.")

        hasil = {
            "tanaman": tanaman,
            "lokasi": lokasi,
            "tanggal": tanggal,
            "score": min(score, 100),
            "factors": faktor,
            "saran": saran_list or ["Semua faktor optimal! Cocok untuk ditanam."]
        }

        return jsonify(hasil), 200

    except Exception as e:
        return jsonify({"error": f"Kesalahan server: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True)
