<template>
  <div class="register-container">
    <div class="back-to-home">
      <router-link to="/" class="back-link">← Kembali ke Beranda</router-link>
    </div>

    <div class="auth-card">
      <div class="card-header">
        <img src="@/assets/AgriEdu Logo.png" alt="AgriEdu Logo" class="logo" />
        <h1 class="title">Bergabung dengan Kami</h1>
        <p class="subtitle">Daftar sekarang untuk memulai perjalanan pertanian Anda.</p>
      </div>

      <button @click="handleGoogleLogin" class="btn btn-google">
        <img src="@/assets/google.png" alt="Google" class="google-icon" />
        Daftar dengan Google
      </button>

      <div class="divider">
        <span class="divider-text">ATAU</span>
      </div>

      <form @submit.prevent="handleRegister" class="auth-form">
        <div class="form-group">
          <label for="username">Nama Pengguna</label>
          <input
            type="text"
            id="username"
            v-model="username"
            placeholder="cth: PetaniCerdas"
            required
          />
        </div>

        <div class="form-group">
          <label for="email">Email</label>
          <input
            type="email"
            id="email"
            v-model="email"
            placeholder="contoh@email.com"
            required
          />
        </div>

        <div class="form-group">
          <label for="password">Password</label>
          <input
            type="password"
            id="password"
            v-model="password"
            placeholder="••••••••"
            required
          />
        </div>

        <div class="form-group">
          <label for="confirm-password">Konfirmasi Password</label>
          <input
            type="password"
            id="confirm-password"
            v-model="confirmPassword"
            placeholder="••••••••"
            required
          />
          <transition name="fade">
            <p v-if="passwordMismatch" class="error-message">Password tidak cocok.</p>
          </transition>
        </div>

        <button type="submit" class="btn btn-primary register-btn">DAFTAR SEKARANG</button>
      </form>

      <div class="card-footer">
        <p>
          Sudah punya akun?
          <router-link to="/login" class="login-link">Masuk di sini</router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';

const username = ref('');
const email = ref('');
const password = ref('');
const confirmPassword = ref('');

// Validasi password minimal 8 karakter dan harus unik (kombinasi huruf, angka, simbol)
const isPasswordStrong = computed(() => {
  const pwd = password.value;
  // Syarat: panjang ≥ 8, ada huruf besar, huruf kecil, angka, simbol
  const minLength = pwd.length >= 8;
  const hasUpper = /[A-Z]/.test(pwd);
  const hasLower = /[a-z]/.test(pwd);
  const hasNumber = /[0-9]/.test(pwd);
  const hasSymbol = /[^A-Za-z0-9]/.test(pwd);
  return minLength && hasUpper && hasLower && hasNumber && hasSymbol;
});

// Validasi konfirmasi password
const passwordMismatch = computed(() => {
  return confirmPassword.value && password.value !== confirmPassword.value;
});

const handleRegister = () => {
  if (!isPasswordStrong.value) {
    alert('Password harus minimal 8 karakter, mengandung huruf besar, huruf kecil, angka, dan simbol.');
    return;
  }

  if (passwordMismatch.value) {
    alert('Konfirmasi password tidak cocok!');
    return;
  }

  console.log('Registering with:', {
    username: username.value,
    email: email.value,
    password: password.value,
  });
  alert('Proses Registrasi disimulasikan!');
};

const handleGoogleLogin = () => {
  console.log('Registering with Google...');
  alert('Proses Daftar dengan Google disimulasikan!');
}
</script>

<style scoped>

.error-message {
  color: #D32F2F;
  font-size: 0.85rem;
  margin-top: 0.5rem;
}

.register-container {
  background-color: #f1f9e9;
  color: #222;
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
  padding: 2rem;
  position: relative; /* supaya back-to-home absolute ada konteks */
}

.auth-card {
  background-color: #fff;
  padding: 2.5rem;
  border-radius: 20px;
  box-shadow: 0 15px 30px rgba(150, 75, 0, 0.1);
  width: 100%;
  max-width: 400px;
  text-align: center;
  animation: fadeInZoom 0.8s ease-out forwards;
}

.card-header {
  margin-bottom: 2rem;
}

.logo {
  width: 70px;
  margin-bottom: 0.5rem;
}

.title {
  font-size: 1.8rem;
  font-weight: 700;
  color: #38761d;
  margin-bottom: 0.5rem;
}

.subtitle {
  font-size: 1rem;
  color: #666;
}

/* Form */
.auth-form {
  display: flex;
  flex-direction: column;
  gap: 1.2rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.4rem;
  font-weight: 600;
  color: #222;
  font-size: 0.95rem;
  text-align: left;
}

.form-group input {
  width: 100%;
  padding: 0.8rem 1rem;
  border: 2px solid #ddd;
  border-radius: 10px;
  font-size: 1rem;
  box-sizing: border-box;
  transition: border-color 0.3s ease, box-shadow 0.3s ease;
}

.form-group input:focus {
  outline: none;
  border-color: #38761d;
  box-shadow: 0 0 0 4px rgba(56, 118, 29, 0.15);
}

.error-message {
  color: #d32f2f;
  font-size: 0.85rem;
  margin-top: 0.5rem;
}

/* Tombol */
.btn {
  padding: 1rem 2rem;
  border: none;
  border-radius: 10px;
  font-size: 1rem;
  font-weight: bold;
  cursor: pointer;
  width: 100%;
  transition: all 0.3s ease;
}

.btn-primary {
  background-color: #38761d;
  color: #fff;
  margin-top: 1rem;
}

.btn-primary:hover {
  background-color: #2e6219;
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(56, 118, 29, 0.3);
}

.btn-google {
  background-color: #fff;
  color: #222;
  border: 1px solid #ccc;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.75rem;
  margin-bottom: 1.5rem;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  font-weight: 500;
}

.btn-google:hover {
  background-color: #f7f7f7;
  border-color: #aaa;
}

.google-icon {
  width: 20px;
  height: 20px;
}

/* Divider & Footer */
.divider {
  display: flex;
  align-items: center;
  text-align: center;
  margin: 1.5rem 0;
  font-size: 0.9rem;
  color: #888;
}

.divider::before,
.divider::after {
  content: "";
  flex: 1;
  border-bottom: 1px solid #e0e0e0;
}

.divider:not(:empty)::before {
  margin-right: 0.75em;
}

.divider:not(:empty)::after {
  margin-left: 0.75em;
}

.card-footer {
  margin-top: 2rem;
  font-size: 0.95rem;
  color: #666;
}

.login-link {
  color: #38761d;
  font-weight: 700;
  text-decoration: none;
}

.login-link:hover {
  text-decoration: underline;
}

.back-to-home {
  position: absolute;
  top: 2rem;
  left: 2rem;
}

.back-link {
  color: #38761d;
  text-decoration: none;
  font-weight: 600;
  background-color: #fff;
  padding: 0.5rem 1rem;
  border-radius: 25px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
}

.back-link:hover {
  background-color: #f1f9e9;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
}

/* Animasi */
@keyframes fadeInZoom {
  from {
    opacity: 0;
    transform: scale(0.95);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

/* Responsif */
@media (max-width: 500px) {
  .register-container {
    padding: 1rem;
  }
  .auth-card {
    padding: 2rem 1.5rem;
    border-radius: 15px;
  }
  .title {
    font-size: 1.5rem;
  }
  .back-to-home {
    top: 1rem;
    left: 1rem;
  }
  .back-link {
    font-size: 0.9rem;
  }
}
</style>
