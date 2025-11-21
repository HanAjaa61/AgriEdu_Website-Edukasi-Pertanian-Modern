<template>
  <div class="bot-wrapper">
    <!-- Bot Icon -->
    <div 
      @click="toggleBot" 
      :class="['agribot-icon-wrapper', { 'is-pulsing': !botOpen }]">
      <div class="agribot-icon-inner">
        <img :src="AgriBotIcon" alt="AgriBot Icon" class="agribot-icon-img"/>
      </div>
    </div>

    <!-- Feature & Form Transitions -->
    <transition name="panel-switch" mode="out-in">
      <!-- Feature Panel -->
      <div 
        v-if="botOpen && !featureSelected" 
        key="feature-panel"
        class="feature-panel"
      >
        <h3 class="feature-panel-title">AgriBot</h3>
        <ul class="feature-list">
          <li 
            v-for="(feature, index) in features" 
            :key="index" 
            @click="selectFeature(feature.id)"
            class="feature-item"
          >
            <span class="feature-emoji">{{ feature.emoji }}</span>
            {{ feature.name }}
          </li>
        </ul>
      </div>

      <!-- Form Overlay -->
      <div 
        v-else-if="featureSelected" 
        key="form-overlay" 
        class="form-overlay"
      >
        <div class="form-card">
          <button @click="resetFeature" class="close-form-btn" title="Kembali">&times;</button>
          <h2 class="form-title">{{ currentFeature.emoji }} {{ currentFeature.name }}</h2>

          <form @submit.prevent="handleSubmit">
            <!-- Feature 1 -->
            <div v-if="featureSelected === 1" class="form-section-group">
              <div class="form-group">
                <label>Jenis Tanaman:</label>
                <select v-model="form1.jenisTanaman" @change="resetNamaTanaman(1)" class="form-input" required>
                  <option value="">-- Pilih Jenis --</option>
                  <option value="buah-buahan">Buah-buahan 🍎</option>
                  <option value="pertanian-perkebunan">Pertanian & Perkebunan 🌾</option>
                </select>
              </div>

              <div class="form-group" v-if="form1.jenisTanaman">
                <label>Nama {{ form1.jenisTanaman === 'buah-buahan' ? 'Buah' : 'Tanaman' }}:</label>
                <select v-model="form1.namaTanaman" class="form-input" required>
                  <option value="">-- Pilih Tanaman --</option>
                  <option v-for="item in namaTanamanOptions(form1.jenisTanaman)" :key="item" :value="item">{{ item }}</option>
                </select>
              </div>

              <div class="form-group">
                <label>Tanggal Rencana Tanam:</label>
                <input type="date" v-model="form1.tanggalTanam" class="form-input" required />
              </div>

              <div class="form-group">
                <label>Lokasi (Nama Kota):</label>
                <input type="text" v-model="form1.lokasi" placeholder="Contoh: Bandung" class="form-input" required />
              </div>

              <div class="form-group">
                <label>Jenis Tanah:</label>
                <select v-model="form1.jenisTanah" class="form-input" required>
                  <option value="">-- Pilih Jenis Tanah --</option>
                  <option v-for="tanah in jenisTanahOptions" :key="tanah.name" :value="tanah.name">{{ tanah.name }}</option>
                </select>
              </div>

              <div v-if="selectedJenisTanah(form1.jenisTanah)" class="soil-info-card">
                <h4>Contoh Foto: {{ selectedJenisTanah(form1.jenisTanah).name }}</h4>
                <img :src="selectedJenisTanah(form1.jenisTanah).photo" :alt="selectedJenisTanah(form1.jenisTanah).name" class="soil-photo-preview"/>
              </div>
            </div>

            <!-- Feature 2 -->
            <div v-else-if="featureSelected === 2" class="form-section-group">
              <div class="form-group">
                <label>Jenis Tanaman:</label>
                <select v-model="form2.jenisTanaman" @change="resetNamaTanaman(2)" class="form-input" required>
                  <option value="">-- Pilih Jenis --</option>
                  <option value="buah-buahan">Buah-buahan 🍎</option>
                  <option value="pertanian-perkebunan">Pertanian & Perkebunan 🌾</option>
                </select>
              </div>

              <div class="form-group" v-if="form2.jenisTanaman">
                <label>Nama {{ form2.jenisTanaman === 'buah-buahan' ? 'Buah' : 'Tanaman' }}:</label>
                <select v-model="form2.namaTanaman" class="form-input" required>
                  <option value="">-- Pilih Tanaman --</option>
                  <option v-for="item in namaTanamanOptions(form2.jenisTanaman)" :key="item" :value="item">{{ item }}</option>
                </select>
              </div>

              <div class="form-group">
                <label>Lokasi (Nama Kota):</label>
                <input type="text" v-model="form2.lokasi" placeholder="Contoh: Bandung" class="form-input" required />
              </div>

              <div class="form-group">
                <label>Jenis Tanah:</label>
                <select v-model="form2.jenisTanah" class="form-input" required>
                  <option value="">-- Pilih Jenis Tanah --</option>
                  <option v-for="tanah in jenisTanahOptions" :key="tanah.name" :value="tanah.name">{{ tanah.name }}</option>
                </select>
              </div>

              <div v-if="selectedJenisTanah(form2.jenisTanah)" class="soil-info-card">
                <h4>Contoh Foto: {{ selectedJenisTanah(form2.jenisTanah).name }}</h4>
                <img :src="selectedJenisTanah(form2.jenisTanah).photo" :alt="selectedJenisTanah(form2.jenisTanah).name" class="soil-photo-preview"/>
              </div>
            </div>

            <!-- Feature 3 -->
            <div v-else-if="featureSelected === 3" class="feature-3-container">
              <div v-for="(kegiatan, index) in form3.kegiatan" :key="index" class="activity-card">
                <button v-if="form3.kegiatan.length > 1" @click.prevent="removeKegiatan(index)" class="remove-activity-btn">&times;</button>
                <h4>Kegiatan #{{ index + 1 }}</h4>
                <div class="form-group">
                  <label>Nama Kegiatan:</label>
                  <input type="text" v-model="kegiatan.nama" placeholder="Contoh: Pemupukan" class="form-input" required/>
                </div>
                <div class="form-group">
                  <label>Catatan Tambahan:</label>
                  <textarea v-model="kegiatan.catatan" placeholder="Contoh: Gunakan pupuk NPK" class="form-input textarea"></textarea>
                </div>
                <div class="form-group">
                  <label>Waktu Kegiatan:</label>
                  <input type="datetime-local" v-model="kegiatan.waktu" class="form-input" required/>
                </div>
              </div>
              <button @click.prevent="addKegiatan" class="add-activity-btn">+ Tambah Kegiatan</button>
              <div class="form-group mt-6 border-t pt-4">
                <label>Email Notifikasi:</label>
                <input type="text" v-model="form3.kontakNotifikasi" placeholder="Masukkan Email" class="form-input" required />
              </div>
            </div>

            <div class="form-actions">
              <button type="submit" class="action-btn">Kirim Permintaan</button>
              <button type="button" class="action-btn reset-btn" @click="resetForm">Reset</button>
            </div>
          </form>
        </div>
      </div>
    </transition>
  </div>
</template>

<script>
import AgriBotIcon from '@/assets/agribot.gif';
import TanahLiatPhoto from '@/assets/liat.jpeg';
import TanahPasirPhoto from '@/assets/pasir.jpg';
import TanahHumusPhoto from '@/assets/humus.jpg';
import TanahVulkanikPhoto from '@/assets/vulkanik.jpg';

export default {
  name: 'Bot',
  data() {
    return {
      AgriBotIcon,
      botOpen: false,
      featureSelected: null,
      features: [
        { id: 1, name: 'Prediksi Waktu Tanam yang Optimal', emoji: '📅' },
        { id: 2, name: 'Rekomendasi Volume penyiraman', emoji: '💧' },
        { id: 3, name: 'Penjadwalan Kegiatan Pertanian dan Perkebunan', emoji: '✅' },
      ],
      dataTanaman: {
        'buah-buahan': ['Mangga', 'Jeruk', 'Apel', 'Pisang', 'Durian', 'Nanas'],
        'pertanian-perkebunan': ['Padi','Jagung','Cabai','Sawi','Bayam','Kangkung','Kopi','Teh','Pohon Karet','Kelapa','Kelapa Sawit'],
      },
      jenisTanahOptions: [
        { name: 'Tanah Liat', photo: TanahLiatPhoto },
        { name: 'Tanah Pasir', photo: TanahPasirPhoto },
        { name: 'Tanah Humus (Gembur)', photo: TanahHumusPhoto },
        { name: 'Tanah Vulkanik', photo: TanahVulkanikPhoto },
      ],
      form1: { jenisTanaman:'', namaTanaman:'', tanggalTanam:'', lokasi:'', jenisTanah:'' },
      form2: { jenisTanaman:'', namaTanaman:'', lokasi:'', jenisTanah:'' },
      form3: { kegiatan:[{ nama:'', waktu:this.getCurrentDateTimeLocal(), catatan:'' }], kontakNotifikasi:'' }
    };
  },
  computed: {
    currentFeature() { return this.features.find(f => f.id===this.featureSelected) || {}; }
  },
  methods: {
    toggleBot(){ this.botOpen = !this.botOpen; if(!this.botOpen)this.featureSelected=null; },
    selectFeature(id){ this.featureSelected=id; },
    resetFeature(){ this.featureSelected=null; },
    resetForm(){
      if(this.featureSelected===1) this.form1={ jenisTanaman:'', namaTanaman:'', tanggalTanam:'', lokasi:'', jenisTanah:'' };
      else if(this.featureSelected===2) this.form2={ jenisTanaman:'', namaTanaman:'', lokasi:'', jenisTanah:'' };
      else if(this.featureSelected===3) this.form3={ kegiatan:[{ nama:'', waktu:this.getCurrentDateTimeLocal(), catatan:'' }], kontakNotifikasi:'' };
    },
    namaTanamanOptions(jenis){ return this.dataTanaman[jenis]||[]; },
    resetNamaTanaman(formId){ if(formId===1)this.form1.namaTanaman=''; if(formId===2)this.form2.namaTanaman=''; },
    selectedJenisTanah(jenis){ return this.jenisTanahOptions.find(t=>t.name===jenis); },
    getCurrentDateTimeLocal(){ const now=new Date(); return `${now.getFullYear()}-${String(now.getMonth()+1).padStart(2,'0')}-${String(now.getDate()).padStart(2,'0')}T${String(now.getHours()).padStart(2,'0')}:${String(now.getMinutes()).padStart(2,'0')}`; },
    addKegiatan(){ this.form3.kegiatan.push({ nama:'', waktu:this.getCurrentDateTimeLocal(), catatan:'' }); },
    removeKegiatan(i){ if(this.form3.kegiatan.length>1)this.form3.kegiatan.splice(i,1); },
    handleSubmit(){
      let data={}; if(this.featureSelected===1)data=this.form1; else if(this.featureSelected===2)data=this.form2; else data=this.form3;
      console.log(`Submitting ${this.currentFeature.name}:`,data);
      alert(`Data berhasil dikirim untuk fitur ${this.currentFeature.name}!`);
      this.resetFeature(); this.botOpen=false;
    }
  }
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap');

.bot-wrapper{position:relative;font-family:'Montserrat',sans-serif;}

.agribot-icon-wrapper{position:fixed;bottom:30px;right:30px;cursor:pointer;border-radius:50%;padding:6px;box-shadow:0 4px 12px rgba(0,0,0,0.2);background:white;z-index:500;transition:all 0.3s;}
.agribot-icon-inner{width:64px;height:64px;border-radius:50%;overflow:hidden;border:4px solid white;transition:transform 0.5s;}
.agribot-icon-inner:hover{transform:scale(1.1);}
.agribot-icon-img{width:100%;height:100%;object-fit:cover;display:block;}
@keyframes pulse-green{0%{box-shadow:0 0 0 0 rgba(16,185,129,0.7);}70%{box-shadow:0 0 0 16px rgba(16,185,129,0);}100%{box-shadow:0 0 0 0 rgba(16,185,129,0);} }
.is-pulsing{animation:pulse-green 2s infinite ease-out;}

.feature-panel{position:fixed;bottom:110px;right:30px;width:280px;background:white;border-radius:12px;box-shadow:0 10px 25px rgba(0,0,0,0.25);padding:16px;z-index:600;border:1px solid #e0f2f1;}
.feature-panel-title{font-size:1.15rem;font-weight:700;color:#047857;margin-bottom:12px;padding-bottom:8px;border-bottom:2px solid #a7f3d0;}
.feature-list{list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:8px;}
.feature-item{padding:10px 12px;background:#f0fdf4;border-radius:8px;cursor:pointer;transition:0.2s;font-size:0.95rem;color:#374151;font-weight:500;display:flex;align-items:center;}
.feature-item:hover{background:#d1fae5;transform:translateY(-2px);box-shadow:0 2px 5px rgba(0,0,0,0.1);}
.feature-emoji{margin-right:8px;font-size:1.2rem;}
.slide-up-enter-active,.slide-up-leave-active{transition:all 0.3s ease-out;}
.slide-up-enter,.slide-up-leave-to{opacity:0;transform:translateY(20px);}

.form-overlay{position:fixed;top:0;left:0;right:0;bottom:0;background:rgba(247,250,252,0.95);backdrop-filter:blur(4px);z-index:1000;display:flex;align-items:center;justify-content:center;padding:20px;overflow:hidden;}

.form-card{max-width:800px;width:100%;max-height:90vh;background:white;border-radius:16px;box-shadow:0 15px 40px rgba(0,0,0,0.3);padding:30px;position:relative;border-top:5px solid #059669;display:flex;flex-direction:column;overflow:hidden;}
.close-form-btn{position:absolute;top:20px;right:20px;font-size:2rem;font-weight:bold;color:#9ca3af;background:none;border:none;cursor:pointer;transition:0.3s;}
.close-form-btn:hover{color:#ef4444;transform:rotate(90deg);}
.form-title{font-size:1.1rem;font-weight:800;color:#047857;margin-bottom:25px;padding-top:10px;padding-bottom:20px;border-bottom:1px solid #d1fae5;margin-top:20px;}

.form-section-group{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px;margin-bottom:30px;}
.form-group{display:flex;flex-direction:column;margin-bottom:15px;}
.form-input{padding:10px 12px;border:1px solid #d1d5db;border-radius:8px;font-size:1rem;background:#f9fafb;transition:0.3s;}
.form-input:focus{border-color:#059669;box-shadow:0 0 0 3px rgba(5,150,105,0.2);outline:none;background:white;}
.form-input.textarea{resize:vertical;height:80px;}

.form-actions{display:flex;justify-content:center;gap:15px;margin-top:20px;flex-wrap:wrap;}
.action-btn{flex:1 1 140px;padding:12px 0;background:#059669;color:white;border:none;border-radius:8px;font-size:1.1rem;font-weight:700;cursor:pointer;transition:0.3s;text-align:center;}
.action-btn:hover{background:#047857;transform:translateY(-2px);box-shadow:0 4px 10px rgba(5,150,105,0.4);}
.reset-btn{background:#ef4444;}
.reset-btn:hover{background:#dc2626;}

.soil-info-card{grid-column:1/-1;padding:15px;background:#fffbeb;border:1px solid #fde68a;border-radius:10px;text-align:center;}
.soil-photo-preview{width:100%;max-height:150px;object-fit:cover;border-radius:8px;margin:0 auto;display:block;box-shadow:0 2px 8px rgba(0,0,0,0.1);}

.activity-card{padding:15px;border:1px solid #c7d2fe;border-radius:10px;background:#eef2ff;margin-bottom:15px;position:relative;}
.remove-activity-btn{position:absolute;top:10px;right:10px;background:none;border:none;color:#ef4444;font-size:1.5rem;cursor:pointer;transition:0.2s;}
.remove-activity-btn:hover{transform:scale(1.1);}
.add-activity-btn{width:100%;padding:10px;background:none;border:2px dashed #34d399;color:#059669;border-radius:8px;font-weight:600;cursor:pointer;transition:0.3s;}
.add-activity-btn:hover{background:#d1fae5;}

.feature-3-container{display:flex;flex-direction:column;gap:15px;overflow-y:auto;max-height:400px;padding-right:5px;}

.fade-scale-enter-active,.fade-scale-leave-active{transition:all 0.3s ease-out;}
.fade-scale-enter,.fade-scale-leave-to{opacity:0;transform:scale(0.9);}

.panel-switch-enter-active, .panel-switch-leave-active {
  transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
}
.panel-switch-enter-from {
  opacity: 0;
  transform: translateY(40px) scale(0.95);
}
.panel-switch-leave-to {
  opacity: 0;
  transform: translateY(-40px) scale(0.95);
}

h4 {
  padding-bottom: 18px;
}
</style>
