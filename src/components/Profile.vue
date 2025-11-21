<template>
  <div class="profile-page">
    <div class="profile-container">
      <h1 class="title">Profil</h1>
      <form @submit.prevent="saveProfile" class="profile-form">
        
        <!-- Foto Profil -->
        <div class="form-group">
          <label for="profilePic" class="label">Foto Profil</label>
          <div class="profile-pic-wrapper">
            <img
              v-if="previewImage"
              :src="previewImage"
              alt="Preview"
              class="preview-img"
            />
            <img
              v-else
              src="@/assets/default.png"
              alt="Default"
              class="preview-img"
            />
            <input type="file" id="profilePic" @change="handleFileUpload" />
          </div>
        </div>

        <!-- Username -->
        <div class="form-group">
          <label for="username" class="label">Nama Pengguna</label>
          <input type="text" id="username" v-model="username" required />
        </div>

        <!-- Email -->
        <div class="form-group">
          <label for="email" class="label">Email</label>
          <input type="email" id="email" v-model="email" required />
        </div>

        <!-- Password -->
        <div class="form-group">
          <label for="password" class="label">Password Baru</label>
          <input
            type="password"
            id="password"
            v-model="password"
            placeholder="••••••••"
          />
        </div>

        <!-- Tombol -->
        <div class="form-actions">
          <button type="submit" class="btn-save">Simpan</button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";

const username = ref("PetaniCerdas");
const email = ref("contoh@email.com");
const password = ref("");
const previewImage = ref(null);

const handleFileUpload = (e) => {
  const file = e.target.files[0];
  if (file) {
    previewImage.value = URL.createObjectURL(file);
  }
};

const saveProfile = () => {
  console.log("Profil disimpan:", {
    username: username.value,
    email: email.value,
    password: password.value,
    photo: previewImage.value,
  });
  alert("✅ Perubahan profil berhasil disimpan!");
};
</script>

<style scoped>
/* Halaman khusus profile */
.profile-page {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: flex-start;
  padding: 2rem 1rem;

  /* === pilih salah satu warna background === */
  background-color: #166534; /* hijau muda lembut */
  /* background-color: #166534; */ /* hijau tua solid */
}

/* Container card putih */
.profile-container {
  max-width: 500px;
  width: 100%;
  margin: 0 auto;
  padding: 2rem;
  background: #fff;
  border-radius: 16px;
  box-shadow: 0 6px 16px rgba(0,0,0,0.2);
  animation: fadeIn 0.6s ease-in-out;
}

/* Judul */
.title {
  text-align: center;
  margin-bottom: 2rem;
  font-size: 1.6rem;
  font-weight: 700;
  color: #166534;
  font-family: 'Montserrat', sans-serif;
}

/* Form */
.profile-form {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

/* Group */
.form-group {
  display: flex;
  flex-direction: column;
}

.label {
  font-weight: 600;
  margin-bottom: 0.5rem;
  color: #333;
  font-family: 'Poppins', sans-serif;
}

/* Input */
input[type="text"],
input[type="email"],
input[type="password"] {
  padding: 0.8rem 1rem;
  border: 2px solid #d1d5db;
  border-radius: 10px;
  transition: all 0.3s ease;
  font-size: 1rem;
}
input:focus {
  border-color: #166534;
  outline: none;
  box-shadow: 0 0 6px rgba(22, 101, 52, 0.3);
}

/* Foto Profil */
.profile-pic-wrapper {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.preview-img {
  width: 90px;
  height: 90px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #166534;
  box-shadow: 0 4px 10px rgba(0,0,0,0.1);
  transition: transform 0.3s ease;
}
.preview-img:hover {
  transform: scale(1.08);
}

/* Tombol */
.form-actions {
  text-align: center;
}

.btn-save {
  background: #4caf50;
  color: #fff;
  border: none;
  padding: 0.9rem 1.5rem;
  border-radius: 10px;
  cursor: pointer;
  font-weight: 600;
  font-size: 1rem;
  transition: all 0.3s ease;
}
.btn-save:hover {
  background: #14532d;
  transform: translateY(-2px);
  box-shadow: 0 6px 15px rgba(22,101,52,0.3);
}

/* Animasi */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(15px); }
  to { opacity: 1; transform: translateY(0); }
}

/* Responsif */
@media (max-width: 600px) {
  .profile-container {
    padding: 1.5rem;
  }
  .title {
    font-size: 1.3rem;
  }
  .preview-img {
    width: 70px;
    height: 70px;
  }
}
</style>
