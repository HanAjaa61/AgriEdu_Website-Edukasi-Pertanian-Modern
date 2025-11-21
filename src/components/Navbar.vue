<template>
  <nav class="navbar">
    <div class="navbar-container">
      <!-- Logo -->
      <RouterLink to="/" class="navbar-logo">
        <img src="@/assets/AgriEdu Logo.png" alt="AgriEdu Logo" class="logo-img" />
        <span class="logo-text">AgriEdu</span>
      </RouterLink>

      <!-- Kanan: menu + profile -->
      <div class="right-section">
        <ul class="nav-links">
          <li><RouterLink to="/">Home</RouterLink></li>
          <Transition name="fade-slide">
            <li v-if="!isSpecialPage">
              <a href="#about-us">About</a>
            </li>
          </Transition>
          <li><RouterLink to="/education">Education</RouterLink></li>
          <li><RouterLink to="/forum">Forum</RouterLink></li>
        </ul>

        <!-- Profile di kanan -->
        <div class="profile-container">
          <RouterLink to="/profile" class="profile-link">
            <img src="@/assets/default.png" alt="Profile" class="profile" />
          </RouterLink>
        </div>

        <!-- Hamburger (mobile) -->
        <div :class="['hamburger', { 'is-active': isMobileMenuOpen }]" @click="toggleMobileMenu">
          <span class="bar"></span>
          <span class="bar"></span>
          <span class="bar"></span>
        </div>
      </div>
    </div>

    <!-- Mobile Menu -->
    <ul :class="['mobile-menu', { 'is-open': isMobileMenuOpen }]">
      <li><RouterLink to="/" @click="closeMobileMenu">Home</RouterLink></li>
      <Transition name="fade-slide">
        <li v-if="!isSpecialPage">
          <a href="#about-us" @click="closeMobileMenu">About</a>
        </li>
      </Transition>
      <li><RouterLink to="/education" @click="closeMobileMenu">Education</RouterLink></li>
      <li><RouterLink to="/forum" @click="closeMobileMenu">Forum</RouterLink></li>
      <li><RouterLink to="/profile" @click="closeMobileMenu">Profile</RouterLink></li>
    </ul>
  </nav>
</template>

<script setup>
import { ref, computed } from 'vue';
import { RouterLink, useRoute } from 'vue-router';

const isMobileMenuOpen = ref(false);
const route = useRoute();

const isSpecialPage = computed(() => {
  return route.path.includes('/education') || route.path.includes('/forum');
});

const toggleMobileMenu = () => {
  isMobileMenuOpen.value = !isMobileMenuOpen.value;
};

const closeMobileMenu = () => {
  isMobileMenuOpen.value = false;
};
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&display=swap');

/* Container utama */
.navbar {
  background-color: #166534;
  padding: 0.7rem 1.1rem;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  position: sticky;
  top: 0;
  z-index: 1000;
}

.navbar-container {
  max-width: 1280px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

/* Logo */
.navbar-logo {
  display: flex;
  align-items: center;
  text-decoration: none;
  color: #fff;
}
.logo-img {
  height: 40px;
  width: 40px;
  margin-right: 0.75rem;
}
.logo-text {
  font-size: 1.4rem;
  font-family: 'Montserrat', sans-serif;
  font-weight: 600;
}

/* Right section: menu + profile + hamburger */
.right-section {
  display: flex;
  align-items: center;
  gap: 1.2rem;
}

/* Nav links desktop */
.nav-links {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  gap: 1.5rem;
  font-family: 'Poppins', sans-serif;
  font-weight: 600;
}

.nav-links a {
  color: #fff;
  text-decoration: none;
  font-size: 1rem;
  transition: color 0.3s ease;
  position: relative;
}
.nav-links a:hover {
  color: #d1fae5;
}
.nav-links a::after {
  content: '';
  position: absolute;
  bottom: -5px;
  left: 0;
  width: 0;
  height: 2px;
  background-color: #d1fae5;
  transition: width 0.3s ease-in-out;
}
.nav-links a:hover::after {
  width: 100%;
}

/* Profile */
.profile-container {
  position: fixed;
  right: 30px;
  align-items: center;
}

.profile {
  width: 36px;
  height: 36px;
  object-fit: cover;
}

/* Hamburger */
.hamburger {
  display: none;
  flex-direction: column;
  justify-content: space-between;
  width: 28px;
  height: 20px;
  cursor: pointer;
}
.bar {
  display: block;
  width: 100%;
  height: 3px;
  background-color: #fff;
}

/* Mobile menu */
.mobile-menu {
  list-style: none;
  margin: 0;
  padding: 1rem 0;
  background-color: #14532d;
  display: flex;
  flex-direction: column;
  text-align: center;
  position: absolute;
  top: 100%;
  left: 0;
  width: 100%;
  transform: translateX(-100%);
  opacity: 0;
  transition: transform 0.4s ease, opacity 0.4s ease;
  font-family: 'Poppins', sans-serif;
  font-weight: 600;
}

/* Mobile menu open */
.mobile-menu.is-open {
  transform: translateX(0);
  opacity: 1;
}

/* Mobile menu links: putih dan tanpa underline */
.mobile-menu a {
  color: #fff;           /* putih */
  text-decoration: none; /* hilangkan underline */
  font-size: 1rem;
  display: block;
  padding: 0.7rem 0;
  transition: color 0.3s ease;
}

.mobile-menu a:hover {
  color: #d1fae5; /* warna saat hover */
}

/* Responsive */
@media (max-width: 768px) {
  .nav-links {
    display: none;
  }
  .hamburger {
    display: flex;
  }
  .profile-container {
    display: none; 
  }
}
</style>

