<template>
  <div class="login-container">
    <div class="login-card">
      <!-- Logo -->
      <img src="@/assets/AgriEdu Logo.png" alt="Logo" class="logo" />

      <!-- Judul -->
      <h2>Login</h2>

      <!-- Form -->
      <form @submit.prevent="handleLogin">
        <input type="text" placeholder="Email" required />
        <input type="password" placeholder="Password" required />
        <button type="submit" class="btn-login">Login</button>
      </form>

      <!-- Lupa password -->
      <div class="forgot-password">
        <a href="#">Lupa Password?</a>
      </div>

      <!-- Garis pemisah -->
      <div class="divider">
        <span>atau</span>
      </div>

      <!-- Tombol Google -->
      <button class="btn-google">
        <img src="@/assets/google.png" alt="Google" class="google-icon" />
        Login dengan Google
      </button>

      <!-- Belum punya akun -->
      <div class="register">
        Belum buat akun? <a href="/daftar">Daftar</a>
      </div>

      <!-- Kembali ke landing page -->
      <div class="back-home">
        <router-link to="/">← Kembali ke Halaman Utama</router-link>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: "Login",
  methods: {
    handleLogin() {
      alert("Login clicked!");
    },
  },
};
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  background: #166534; /* hijau solid */
  font-family: Arial, sans-serif;
}

.login-card {
  background: #fff;
  padding: 2rem;
  border-radius: 16px;
  width: 100%;
  max-width: 360px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
  text-align: center;
  animation: fadeIn 0.6s ease-in-out;
}

.logo {
  width: 70px;
  margin-bottom: 1rem;
}

h2 {
  margin-bottom: 1.5rem;
  color: #333;
}

form input {
  width: 100%;
  padding: 0.75rem;
  margin-bottom: 1rem;
  border: 1px solid #ccc;
  border-radius: 8px;
  outline: none;
  transition: 0.3s;
}

form input:focus {
  border-color: #4caf50;
  box-shadow: 0 0 6px rgba(76, 175, 80, 0.5);
}

.btn-login {
  width: 100%;
  padding: 0.8rem;
  background: #4caf50;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
  transition: 0.3s;
}

.btn-login:hover {
  background: #43a047;
}

.forgot-password {
  text-align: right;
  margin: 0.5rem 0 1rem 0;
}

.forgot-password a {
  font-size: 0.9rem;
  color: #4caf50;
  text-decoration: none;
}

.forgot-password a:hover {
  text-decoration: underline;
}

.divider {
  display: flex;
  align-items: center;
  text-align: center;
  color: #666;
  margin: 1rem 0;
}

.divider::before,
.divider::after {
  content: "";
  flex: 1;
  border-bottom: 1px solid #ccc;
}

.divider:not(:empty)::before {
  margin-right: 0.75em;
}
.divider:not(:empty)::after {
  margin-left: 0.75em;
}

.btn-google {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  width: 100%;
  padding: 0.8rem;
  border: 1px solid #ccc;
  border-radius: 8px;
  background: white;
  cursor: pointer;
  font-size: 1rem;
  transition: 0.3s;
}

.btn-google:hover {
  background: #f5f5f5;
}

.google-icon {
  width: 20px;
  height: 20px;
}

.register {
  margin-top: 1rem;
  font-size: 0.95rem;
  color: #555;
}

.register a {
  color: #4caf50;
  font-weight: bold;
  text-decoration: none;
}

.register a:hover {
  text-decoration: underline;
}

.back-home {
  margin-top: 1.5rem;
}

.back-home a {
  font-size: 0.9rem;
  color: #795548; /* coklat tanah */
  text-decoration: none;
}

.back-home a:hover {
  text-decoration: underline;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(-15px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
