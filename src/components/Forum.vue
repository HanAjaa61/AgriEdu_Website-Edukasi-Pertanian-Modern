<template>
  <div class="forum-container">
    <header class="forum-header">
      <div class="header-content">
        <h1 class="page-title">
          <i class="fas fa-comments page-icon"></i> Forum AgriEdu
        </h1>
        <p class="subtitle">Berbagi pengetahuan, diskusi, dan cari solusi bersama para petani dan ahli.</p>
        <button class="create-post-btn" @click="toggleModal">
          <i class="fas fa-plus-circle"></i> Buat Topik Baru
        </button>
      </div>
    </header>

    <div class="forum-main">
      <div class="search-bar">
        <input type="text" placeholder="Cari topik atau kata kunci..." v-model="searchQuery" class="search-input">
        <i class="fas fa-search search-icon"></i>
      </div>

      <div class="topics-grid">
        <div
          v-for="(topic, index) in filteredTopics"
          :key="topic.id"
          class="topic-card"
          :style="{ 'animation-delay': `${index * 0.1}s` }"
        >
          <div class="topic-content">
            <h2 class="topic-title">{{ topic.title }}</h2>
            <p class="topic-meta">
              <span class="topic-author"><i class="fas fa-user-circle"></i> {{ topic.author }}</span>
              <span class="topic-date"><i class="fas fa-clock"></i> {{ topic.date }}</span>
            </p>
            <p class="topic-description">{{ topic.description }}</p>
          </div>
          <div class="topic-stats">
            <div class="stat-item">
              <i class="fas fa-reply"></i>
              <span>{{ topic.replies }} Balasan</span>
            </div>
            <div class="stat-item">
              <i class="fas fa-eye"></i>
              <span>{{ topic.views }} Dilihat</span>
            </div>
          </div>
        </div>
        <div v-if="filteredTopics.length === 0" class="no-results">
          <p>Tidak ada topik yang cocok dengan pencarian Anda.</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { defineComponent, ref, computed } from 'vue';

export default defineComponent({
  name: 'Forum',
  setup() {
    const searchQuery = ref('');
    const showModal = ref(false);

    const forumTopics = ref([
      {
        id: 1,
        title: 'Cara Mengatasi Hama Wereng pada Padi',
        description: 'Saya butuh saran dari teman-teman yang sudah berpengalaman. Wereng di sawah saya semakin banyak dan merusak tanaman.',
        author: 'Budi Santoso',
        date: '12 September 2025',
        replies: 15,
        views: 234,
      },
      {
        id: 2,
        title: 'Tips Memaksimalkan Panen Cabai Merah',
        description: 'Ada yang punya tips khusus untuk perawatan cabai agar hasilnya melimpah dan bebas penyakit?',
        author: 'Siti Aisyah',
        date: '11 September 2025',
        replies: 8,
        views: 189,
      },
      {
        id: 3,
        title: 'Rekomendasi Pupuk Organik untuk Sayuran',
        description: 'Pupuk organik apa yang paling bagus untuk sayuran daun seperti sawi dan selada? Mohon rekomendasinya.',
        author: 'Agus Wijaya',
        date: '10 September 2025',
        replies: 21,
        views: 356,
      },
      {
        id: 4,
        title: 'Teknologi Irigasi Tetes Sederhana',
        description: 'Saya ingin mencoba irigasi tetes tapi dengan budget terbatas. Ada yang bisa share cara buatnya?',
        author: 'Rina Kusuma',
        date: '09 September 2025',
        replies: 5,
        views: 98,
      },
      // Tambahkan data topik lainnya di sini
    ]);

    const filteredTopics = computed(() => {
      const query = searchQuery.value.toLowerCase();
      if (!query) {
        return forumTopics.value;
      }
      return forumTopics.value.filter(topic => {
        return (
          topic.title.toLowerCase().includes(query) ||
          topic.description.toLowerCase().includes(query) ||
          topic.author.toLowerCase().includes(query)
        );
      });
    });

    const toggleModal = () => {
      alert("Fitur 'Buat Topik Baru' akan segera hadir!");
      // Logika untuk menampilkan modal dapat ditambahkan di sini
      showModal.value = !showModal.value;
    };

    return {
      searchQuery,
      filteredTopics,
      showModal,
      toggleModal,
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

@keyframes pulse {
  0% { transform: scale(1); }
  50% { transform: scale(1.05); }
  100% { transform: scale(1); }
}

/* --- General Styling --- */
.forum-container {
  padding: 60px 20px;
  font-family: 'Poppins', sans-serif;
  color: #333;
  max-width: 1280px;
  margin: auto;
}

/* --- Header Section --- */
.forum-header {
  background: linear-gradient(to right, #4CAF50, #81C784);
  color: white;
  padding: 80px 40px;
  border-radius: 20px;
  text-align: center;
  margin-bottom: 50px;
  position: relative;
  overflow: hidden;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
}

.forum-header::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: rgba(255, 255, 255, 0.1);
  transform: rotate(30deg);
}

.header-content {
  position: relative;
  z-index: 1;
  animation: fadeInSlideUp 1s ease-out;
}

.page-title {
  font-family: 'Montserrat', sans-serif;
  font-size: 3.5em;
  font-weight: 700;
  margin-bottom: 10px;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 15px;
}

.page-icon {
  font-size: 1.2em;
}

.subtitle {
  font-size: 1.3em;
  max-width: 700px;
  margin: 0 auto 30px;
}

.create-post-btn {
  background-color: #f7fcf9;
  color: #4CAF50;
  border: none;
  padding: 15px 30px;
  border-radius: 50px;
  font-weight: 600;
  font-size: 1em;
  cursor: pointer;
  transition: all 0.3s ease;
  display: inline-flex;
  align-items: center;
  gap: 10px;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
}

.create-post-btn:hover {
  background-color: #e8f5e9;
  transform: translateY(-3px) scale(1.02);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.15);
}

/* --- Search Bar --- */
.search-bar {
  position: relative;
  max-width: 600px;
  margin: 0 auto 40px;
}

.search-input {
  width: 100%;
  padding: 15px 50px 15px 25px;
  border: 2px solid #ddd;
  border-radius: 50px;
  font-size: 1em;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
}

.search-input:focus {
  outline: none;
  border-color: #4CAF50;
  box-shadow: 0 4px 20px rgba(76, 175, 80, 0.2);
}

.search-icon {
  position: absolute;
  right: 20px;
  top: 50%;
  transform: translateY(-50%);
  color: #999;
  font-size: 1.2em;
}

/* --- Topics Grid --- */
.topics-grid {
  display: grid;
  gap: 30px;
}

.topic-card {
  background-color: #ffffff;
  border-radius: 16px;
  padding: 30px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.08);
  transition: transform 0.4s cubic-bezier(0.25, 0.8, 0.25, 1), box-shadow 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
  animation: fadeInSlideUp 0.8s ease-out forwards;
  opacity: 0;
  transform: translateY(20px);
  cursor: pointer;
}

.topic-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.15);
  background-color: #f0fdf4;
}

.topic-title {
  font-family: 'Montserrat', sans-serif;
  font-size: 1.6em;
  font-weight: 600;
  color: #2e7d32;
  margin-bottom: 10px;
}

.topic-meta {
  display: flex;
  align-items: center;
  gap: 20px;
  font-size: 0.9em;
  color: #777;
  margin-bottom: 15px;
}

.topic-meta i {
  color: #4CAF50;
}

.topic-description {
  font-size: 1em;
  color: #555;
  line-height: 1.6;
}

.topic-stats {
  margin-top: 20px;
  padding-top: 20px;
  border-top: 1px solid #eee;
  display: flex;
  gap: 25px;
  color: #888;
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.9em;
  font-weight: 500;
}

.stat-item i {
  color: #4CAF50;
}

.no-results {
  text-align: center;
  color: #888;
  font-size: 1.2em;
  margin-top: 50px;
  padding: 30px;
  background-color: #f0f0f0;
  border-radius: 10px;
}

/* --- Responsive Adjustments --- */
@media (max-width: 992px) {
  .page-title { 
    font-size: 2.8em; 
  }
  .subtitle { 
    font-size: 1.1em; 
  }
  .forum-header { 
    padding: 60px 30px; 
  }
  .topic-card { 
    padding: 25px; 
  }
  .topic-title { 
    font-size: 1.4em; 
  }
  .topic-meta {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }
}

@media (max-width: 768px) {
  .forum-container {
    padding: 40px 15px;
  }
  .page-title { 
    font-size: 2.2em; 
    gap: 10px; 
  }
  .subtitle { 
    font-size: 1em; 
  }
  .forum-header { 
    padding: 40px 20px; 
    border-radius: 15px;
  }
  .create-post-btn { 
    padding: 12px 25px; 
    font-size: 0.9em; 
  }
  .search-input {
    padding: 12px 45px 12px 20px;
  }
  .topic-card {
    padding: 20px;
  }
  .topic-title {
    font-size: 1.2em;
  }
  .topic-description {
    font-size: 0.95em;
  }
  .topic-stats {
    flex-direction: column;
    align-items: flex-start;
    gap: 15px;
  }
  .topic-meta {
    flex-direction: column;
    align-items: flex-start;
    gap: 8px;
  }
}

@media (max-width: 576px) {
  .page-title {
    font-size: 1.8em;
  }
  .subtitle {
    font-size: 0.9em;
  }
  .forum-header {
    padding: 30px 15px;
  }
  .create-post-btn {
    width: 100%;
    justify-content: center;
    font-size: 0.9em;
  }
  .search-bar {
    margin-bottom: 25px;
  }
  .search-input {
    font-size: 0.9em;
  }
  .topic-card {
    padding: 15px;
  }
  .topic-title {
    font-size: 1.1em;
  }
  .topic-meta {
    font-size: 0.8em;
  }
  .topic-description {
    font-size: 0.9em;
  }

}
</style>