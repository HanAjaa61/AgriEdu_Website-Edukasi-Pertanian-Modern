<template>
  <div class="modul-container">
    <button @click="goBack" class="back-button">
      <i class="fas fa-arrow-left"></i> Kembali
    </button>
    <div class="header-content">
      <div class="icon-circle">{{ babIcon }}</div>
      <h1 class="modul-title">{{ babTitle }}</h1>
      <p class="modul-subtitle">Jelajahi setiap modul untuk memahami {{ babTitle.toLowerCase() }} lebih dalam.</p>
    </div>
    
    <div class="modul-grid">
      <div
        v-for="(modul, index) in filteredModules"
        :key="modul.id"
        class="modul-card"
        :style="{ 'animation-delay': `${index * 0.1}s` }"
        @click="goToModulDetail(modul.id)"
      >
        <div class="modul-header">
          <span class="modul-number">{{ modul.id }}</span>
          <div class="modul-badge" :class="modul.status">{{ modul.statusText }}</div>
        </div>
        <h2 class="modul-name">{{ modul.name }}</h2>
        <p class="modul-description">{{ modul.description }}</p>
        <div class="modul-cta">{{ modul.status === 'completed' ? 'Lihat Lagi' : 'Mulai Modul' }}</div>
      </div>
    </div>
  </div>
</template>

<script>
import { defineComponent, ref, computed, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';

export default defineComponent({
  name: 'ModulList',
  setup() {
    const route = useRoute();
    const router = useRouter();

    const modulesData = ref([
      // Bab 1: Dasar Pertanian
      { bab: 'dasar', id: '1.1', name: 'Pengantar Pertanian: Sejarah & Peran di Masyarakat', description: 'Pelajari asal-usul pertanian dan perannya dalam masyarakat.', status: 'not-started' },
      { bab: 'dasar', id: '1.2', name: 'Prinsip Dasar Agroekologi', description: 'Memahami hubungan antara tanaman dan lingkungannya.', status: 'not-started' },
      { bab: 'dasar', id: '1.3', name: 'Jenis-jenis Pertanian', description: 'Mengenal berbagai kategori pertanian tradisional, modern, organik, hidroponik, dan aquaponik.', status: 'not-started' },
      { bab: 'dasar', id: '1.4', name: 'Siklus Tanaman', description: 'Mengenal siklus tanaman mulai dari benih hingga panen.', status: 'not-started' },

      // Bab 2: Tanah & Media Tanam
      { bab: 'tanah', id: '2.1', name: 'Komposisi dan Sifat Tanah', description: 'Pelajari unsur hara, pH, jenis tanah, dan tekstur tanah.', status: 'not-started' },
      { bab: 'tanah', id: '2.2', name: 'Cara Mengukur pH & Kesuburan Tanah', description: 'Pahami cara menentukan kadar keasaman dan nutrisi tanah untuk memastikan pertumbuhan tanaman yang optimal.', status: 'not-started' },
      { bab: 'tanah', id: '2.3', name: 'Pupuk Organik dan Anorganik', description: 'Mengenal perbedaan yang mendasar antara pupuk organik dan anorganik.', status: 'not-started' },
      { bab: 'tanah', id: '2.4', name: 'Media Tanam Alternatif', description: 'Pelajari metode budidaya modern dengan cocopeat, rockwool, dan sistem hidroponik untuk hasil panen yang lebih efisien dan berkelanjutan.', status: 'not-started' },

      // Bab 3: Pengairan & Pemupukan
      { bab: 'air', id: '3.1', name: 'Teknik Irigasi', description: 'Pelajari berbagai metode penyiraman efisien seperti irigasi tetes, sprinkler, dan fertigasi untuk menghemat air.', status: 'not-started' },
      { bab: 'air', id: '3.2', name: 'Manajemen Kebutuhan Air Tanaman', description: 'Kuasai cara menghitung kebutuhan air harian tanaman berdasarkan jenis, fase tumbuh, dan kondisi cuaca.', status: 'not-started' },
      { bab: 'air', id: '3.3', name: 'Pupuk Dasar & Pemupukan Berimbang', description: 'Pahami pentingnya pupuk dasar dan cara menerapkan pemupukan berimbang untuk nutrisi makro yang lengkap.', status: 'not-started' },
      { bab: 'air', id: '3.4', name: 'Kompos & Pupuk Hijau', description: 'Panduan lengkap membuat kompos dari limbah organik dan cara memanfaatkan pupuk hijau untuk menyuburkan tanah.', status: 'not-started' },

      // Bab 4: Budidaya Tanaman
      { bab: 'budidaya', id: '4.1', name: 'Cara Memilih Benih Berkualitas', description: 'Pelajari kriteria benih unggul dan cara menguji daya kecambah untuk mendapatkan bibit terbaik.', status: 'not-started' },
      { bab: 'budidaya', id: '4.2', name: 'Teknik Penyemaian & Transplantasi', description: 'Kuasai metode penyemaian di polybag, tray, dan cara memindahkan bibit ke lahan tanam dengan aman.', status: 'not-started' },
      { bab: 'budidaya', id: '4.3', name: 'Perawatan Tanaman', description: 'Panduan lengkap perawatan, dari penyiangan, pemangkasan, hingga penopangan tanaman untuk hasil maksimal.', status: 'not-started' },
      { bab: 'budidaya', id: '4.4', name: 'Panen & Pascapanen', description: 'Pelajari indikator panen yang tepat, teknik panen, dan penanganan pascapanen untuk menjaga kualitas produk.', status: 'not-started' },

      // Bab 5: Hama & Penyakit
      { bab: 'hama', id: '5.1', name: 'Identifikasi Hama Utama', description: 'Mengenal berbagai jenis hama seperti serangga, tungau, dan keong serta gejala serangannya pada tanaman.', status: 'not-started' },
      { bab: 'hama', id: '5.2', name: 'Penyakit Tanaman', description: 'Pahami penyakit yang disebabkan oleh jamur, bakteri, dan virus, serta cara mencegah penyebarannya.', status: 'not-started' },
      { bab: 'hama', id: '5.3', name: 'Pengendalian Hayati', description: 'Manfaatkan predator alami dan musuh alami hama untuk mengendalikan populasi hama secara aman.', status: 'not-started' },
      { bab: 'hama', id: '5.4', name: 'Pestisida Nabati dan Kimia', description: 'Pelajari cara membuat pestisida alami dan penggunaan pestisida kimia yang aman dan efektif.', status: 'not-started' },

      // Bab 6: Teknologi Pertanian
      { bab: 'teknologi', id: '6.1', name: 'Pertanian Presisi', description: 'Gunakan data dan teknologi sensor untuk mengoptimalkan penggunaan air, pupuk, dan pestisida.', status: 'not-started' },
      { bab: 'teknologi', id: '6.2', name: 'Smart Farming', description: 'Kendalikan pertanian Anda dari jarak jauh dengan sensor, drone, dan Internet of Things (IoT).', status: 'not-started' },
      { bab: 'teknologi', id: '6.3', name: 'Greenhouse & Vertical Farming', description: 'Kenali sistem pertanian terkontrol di dalam greenhouse dan manfaatkan ruang vertikal untuk meningkatkan produksi.', status: 'not-started' },
      { bab: 'teknologi', id: '6.4', name: 'Mekanisasi Pertanian', description: 'Manfaatkan mesin modern seperti traktor dan alat tanam untuk meningkatkan efisiensi dan produktivitas.', status: 'not-started' },

      // Bab 7: Pertanian Berkelanjutan
      { bab: 'berkelanjutan', id: '7.1', name: 'Pertanian Organik & Ramah Lingkungan', description: 'Pahami prinsip dasar pertanian organik, tanpa bahan kimia sintesis, untuk menjaga kesehatan lingkungan.', status: 'not-started' },
      { bab: 'berkelanjutan', id: '7.2', name: 'Agroforestri', description: 'Pelajari sistem pertanian yang mengintegrasikan pohon dengan tanaman atau ternak untuk ekosistem yang seimbang.', status: 'not-started' },
      { bab: 'berkelanjutan', id: '7.3', name: 'Konservasi Tanah & Air', description: 'Terapkan metode seperti terasering dan irigasi efisien untuk melindungi sumber daya tanah dan air.', status: 'not-started' },
      { bab: 'berkelanjutan', id: '7.4', name: 'Pertanian Urban', description: 'Manfaatkan lahan terbatas di perkotaan untuk budidaya sayuran di atap, vertikal, atau komunitas.', status: 'not-started' },

      // Bab 8: Ekonomi & Kewirausahaan
      { bab: 'ekonomi', id: '8.1', name: 'Manajemen Usaha Tani', description: 'Kelola keuangan, produksi, dan sumber daya manusia untuk bisnis pertanian yang profitable.', status: 'not-started' },
      { bab: 'ekonomi', id: '8.2', name: 'Rantai Distribusi Hasil Pertanian', description: 'Pahami alur distribusi dari petani ke konsumen, termasuk pasca panen dan logistik.', status: 'not-started' },
      { bab: 'ekonomi', id: '8.3', name: 'Branding & Pemasaran Produk Pertanian', description: 'Bangun merek produk Anda dan pelajari strategi pemasaran modern, termasuk melalui media sosial.', status: 'not-started' },
      { bab: 'ekonomi', id: '8.4', name: 'Digitalisasi Pertanian', description: 'Manfaatkan platform digital, komersial digital, dan aplikasi pertanian untuk memperluas jangkauan pasar.', status: 'not-started' },
    ]);
    
    const chaptersData = ref([
      { id: 'dasar', title: 'Dasar Pertanian', icon: '🌱' },
      { id: 'tanah', title: 'Tanah & Media Tanam', icon: '🪴' },
      { id: 'air', title: 'Pengairan & Pemupukan', icon: '💧' },
      { id: 'budidaya', title: 'Budidaya Tanaman', icon: '🌿' },
      { id: 'hama', title: 'Hama & Penyakit', icon: '🐛' },
      { id: 'teknologi', title: 'Teknologi Pertanian', icon: '🚜' },
      { id: 'berkelanjutan', title: 'Pertanian Berkelanjutan', icon: '♻️' },
      { id: 'ekonomi', title: 'Ekonomi & Kewirausahaan', icon: '💰' },
    ]);

    const babId = ref(null);
    const babTitle = ref('');
    const babIcon = ref('');

    const filteredModules = computed(() => {
      return modulesData.value
        .filter(modul => modul.bab === babId.value)
        .map(modul => {
          let statusText = '';
          if (modul.status === 'completed') statusText = 'Selesai';
          else if (modul.status === 'in-progress') statusText = 'Dalam Proses';
          else statusText = 'Belum Mulai';
          return { ...modul, statusText };
        });
    });

    const goToModulDetail = (modulId) => {
      router.push({ name: 'ModulDetail', params: { id: modulId } });
    };

    const goBack = () => {
      router.back();
    };

    onMounted(() => {
      babId.value = route.params.id;
      const chapter = chaptersData.value.find(c => c.id === babId.value);
      if (chapter) {
        babTitle.value = chapter.title;
        babIcon.value = chapter.icon;
      }
    });

    return {
      babId,
      babTitle,
      babIcon,
      filteredModules,
      goBack,
      goToModulDetail,
    };
  },
});
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&display=swap'); 
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.3/css/all.min.css');

@keyframes fadeInSlideUp {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}

.modul-container {
  padding: 60px 20px;
  max-width: 1280px;
  margin: auto;
  font-family: 'Poppins', sans-serif;
  color: #333;
  background-color: #f8fcf9;
  position: relative;
}

.back-button {
  position: absolute;
  top: 30px;
  left: 20px;
  background-color: #e8f5e9;
  color: #1a5e2f;
  border: none;
  padding: 10px 20px;
  border-radius: 50px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 8px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.05);
}

.back-button:hover {
  background-color: #dcedc8;
  transform: translateX(-5px);
  box-shadow: 0 6px 16px rgba(0,0,0,0.1);
}

.header-content {
  text-align: center;
  margin-bottom: 50px;
  animation: fadeInSlideUp 0.8s ease-out forwards;
}

.icon-circle {
  background-color: #d2f3d5;
  border-radius: 50%;
  width: 100px;
  height: 100px;
  display: flex;
  justify-content: center;
  align-items: center;
  margin: 0 auto 20px;
  font-size: 4em;
  color: #fff;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
}

.modul-title {
  color: #1a5e2f;
  font-family: 'Montserrat', sans-serif;
  font-size: 3em;
  font-weight: 700;
  margin-bottom: 10px;
}

.modul-subtitle {
  color: #6c757d;
  font-size: 1.2em;
  max-width: 800px;
  margin: auto;
  line-height: 1.6;
}

.modul-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
}

.modul-card {
  background: #ffffff;
  border-radius: 16px;
  padding: 30px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.08);
  transition: transform 0.4s cubic-bezier(0.25, 0.8, 0.25, 1), box-shadow 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
  animation: fadeInSlideUp 0.8s ease-out forwards;
  opacity: 0;
  transform: translateY(20px);
  display: flex;
  flex-direction: column;
  cursor: pointer;
}

.modul-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.15);
}

.modul-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.modul-number {
  background-color: #e8f5e9;
  color: #1a5e2f;
  font-weight: 700;
  padding: 5px 12px;
  border-radius: 50px;
  font-size: 0.9em;
}

.modul-badge {
  font-size: 0.8em;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 50px;
  color: white;
  text-transform: uppercase;
}

.modul-badge.completed { background-color: #4CAF50; }
.modul-badge.in-progress { background-color: #FFC107; }
.modul-badge.not-started { background-color: #9E9E9E; }

.modul-name {
  font-family: 'Montserrat', sans-serif;
  font-size: 1.5em;
  font-weight: 600;
  color: #2e7d32;
  margin-bottom: 10px;
}

.modul-description {
  font-size: 1em;
  color: #777;
  line-height: 1.5;
  margin-bottom: 20px;
  flex-grow: 1;
}

.modul-cta {
  background-color: #4CAF50;
  color: white;
  padding: 12px 25px;
  border-radius: 8px;
  font-size: 0.95em;
  font-weight: 600;
  text-align: center;
  transition: background-color 0.3s ease, transform 0.2s ease;
  cursor: pointer;
}

.modul-card:hover .modul-cta {
  background-color: #388E3C;
  transform: translateY(-2px);
}

@media (max-width: 992px) {
  .modul-title { font-size: 2.5em; }
  .modul-subtitle { font-size: 1.1em; }
  .modul-grid { grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); }
  .modul-card { padding: 25px; }
}

@media (max-width: 768px) {
  .modul-title { font-size: 2em; }
  .modul-subtitle { font-size: 1em; }
  .modul-grid { grid-template-columns: 1fr; }
  .modul-container { padding: 40px 15px; }
  .back-button { top: 15px; left: 15px; }
}
</style>