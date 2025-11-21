<template>
  <div class="modul-detail-container">
    <button @click="goBack" class="back-button-detail">
      <i class="fas fa-arrow-left"></i> Kembali
    </button>
    
    <div class="content-wrapper" v-if="modul">
      <div class="modul-detail-header">
        <h1 class="modul-detail-title">{{ modul.name }}</h1>
        <div class="modul-detail-badge" :class="modul.status">{{ modul.statusText }}</div>
      </div>
      
      <p class="modul-detail-description">{{ modul.description }}</p>

      <div class="materi-section">
        <h2 class="section-title">Materi Lengkap</h2>
        <p class="materi-text">{{ modul.fullContent }}</p>
      </div>

      <div class="video-section">
        <h2 class="section-title">Video Pembelajaran</h2>
        <div class="video-container">
          <a :href="modul.videoUrl" target="_blank" class="video-link">
            {{ modul.videoLinkText }}
            <i class="fas fa-external-link-alt"></i>
          </a>
        </div>
      </div>
      
      <button v-if="modul.status !== 'completed'" @click="completeModul" class="complete-button">
        Selesaikan Modul <i class="fas fa-check-circle"></i>
      </button>
      <div v-else class="completed-message">
        <i class="fas fa-medal"></i> Selamat, Anda telah menyelesaikan modul ini!
      </div>
    </div>
    <div v-else class="loading-message">
      Memuat modul...
    </div>
  </div>
</template>

<script>
import { defineComponent, ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';

export default defineComponent({
  name: 'ModulDetail',
  setup() {
    const route = useRoute();
    const router = useRouter();
    const modul = ref(null);

    const modulesData = ref([
      // Bab 1: Dasar Pertanian
      {
        id: '1.1',
        name: 'Pengantar Pertanian: Sejarah & Peran di Masyarakat',
        description: 'Pelajari asal-usul pertanian dan perannya dalam masyarakat.',
        fullContent: 'Sejarah pertanian adalah kisah tentang transformasi radikal peradaban manusia. Jauh sebelum era modern, manusia hidup sebagai pemburu-peramu nomaden, bergantung sepenuhnya pada apa yang bisa mereka temukan di alam. Titik balik monumental terjadi sekitar 10.000 SM, sebuah periode yang dikenal sebagai Revolusi Neolitik. Di berbagai wilayah, manusia secara mandiri menemukan cara untuk membudidayakan tanaman dan menjinakkan hewan. Di Bulan Sabit Subur (Timur Tengah), gandum dan jelai menjadi tanaman pertama yang dibudidayakan secara sistematis, sementara di lembah-lembah sungai Asia, padi dan millet mulai ditanam. Revolusi ini menciptakan surplus pangan yang stabil, membebaskan manusia dari keharusan terus-menerus mencari makan. Surplus ini memungkinkan terbentuknya pemukiman permanen, desa, dan kemudian kota. Kehidupan menetap melahirkan struktur sosial yang lebih kompleks: orang-orang mulai berspesialisasi dalam pekerjaan non-pertanian, seperti pandai besi, pembuat tembikar, prajurit, dan pendeta. Hal ini menjadi fondasi bagi pembagian kerja, perdagangan, dan akhirnya, munculnya peradaban-peradaban besar seperti Mesopotamia, Mesir Kuno, dan Peradaban Lembah Indus. Singkatnya, pertanian bukanlah sekadar cara untuk mendapatkan makanan; ia adalah pemicu yang menciptakan peradaban, memungkinkan perkembangan seni, ilmu pengetahuan, dan pemerintahan seperti yang kita kenal sekarang. Di era modern, peran pertanian melampaui sekadar penyedia pangan. Ia adalah pilar ekonomi, penjaga tradisi sosial, dan faktor penting dalam isu lingkungan. Secara ekonomi, pertanian adalah sektor primer yang vital. Ia tidak hanya menyediakan makanan bagi lebih dari 8 miliar penduduk dunia, tetapi juga menjadi pemasok bahan baku utama bagi berbagai industri. Gula dari tebu atau bit, serat dari kapas dan rami, serta minyak dari kelapa sawit dan kedelai adalah contoh bahan mentah yang menggerakkan industri pengolahan makanan, tekstil, dan energi. Pertanian menciptakan jutaan lapangan kerja, dari petani di pedesaan hingga ilmuwan di laboratorium penelitian, dan berkontribusi secara signifikan terhadap Produk Domestik Bruto (PDB) banyak negara, terutama di negara berkembang. Perdagangan komoditas pertanian juga merupakan komponen kunci dalam ekonomi global, memengaruhi harga pasar dan stabilitas geopolitik. Di tingkat sosial, pertanian adalah lebih dari sekadar profesi; ia adalah cara hidup yang mengakar dalam identitas budaya. Banyak festival, ritual, dan perayaan yang ada di berbagai belahan dunia—seperti Thanksgiving di Amerika Serikat, Panen Raya di banyak negara Asia, atau Upacara Bersih Desa di Indonesia—berakar pada siklus tanam dan panen. Pengetahuan tradisional tentang cuaca, tanah, dan tanaman diwariskan dari generasi ke generasi, menciptakan ikatan yang kuat antara manusia dan lingkungan. Pertanian juga memainkan peran penting dalam ketahanan komunitas, memastikan akses pangan lokal dan mengurangi ketergantungan pada rantai pasokan global yang rentan. Di sisi lingkungan, pertanian berada di persimpangan jalan. Praktik pertanian intensif, yang sering kali mengandalkan penggunaan pupuk kimia dan pestisida secara masif, telah menyebabkan degradasi tanah, polusi air, dan hilangnya keanekaragaman hayati. Praktik ini juga berkontribusi pada emisi gas rumah kaca. Namun, di sisi lain, pertanian juga menawarkan solusi. Pertanian berkelanjutan, seperti pertanian organik, agroforestri (menggabungkan pohon dan tanaman pangan), dan pertanian presisi yang menggunakan teknologi canggih, bertujuan untuk meningkatkan produktivitas sambil memulihkan ekosistem dan mengurangi jejak karbon. Tantangan terbesar saat ini adalah bagaimana memenuhi kebutuhan pangan populasi global yang terus bertambah tanpa mengorbankan kesehatan planet kita. Inovasi teknologi seperti pertanian vertikal dan rekayasa genetika menawarkan potensi besar untuk mencapai ketahanan pangan yang berkelanjutan di masa depan.',
        videoUrl: 'https://youtu.be/6Gsk8LClDQ8?si=-qTbN_jIVg7PtntW',
        videoLinkText: 'Video: Sejarah dan Peran Pertanian',
        status: 'not-started',
      },
      {
        id: '1.2',
        name: 'Prinsip Dasar Agroekologi',
        description: 'Memahami hubungan antara tanaman dan lingkungannya.',
        fullContent: 'Prinsip dasar agroekologi adalah pendekatan holistik yang memadukan ekologi dan pertanian untuk merancang sistem pertanian yang berkelanjutan dan berketahanan. Tujuannya bukan hanya untuk meningkatkan produksi pangan, melainkan juga untuk meningkatkan keanekaragaman hayati, melestarikan sumber daya alam, dan membangun ketahanan sosial-ekonomi petani. Agroekologi berlandaskan beberapa prinsip kunci yang membedakannya dari pertanian konvensional. Pertama, siklus nutrisi dan energi. Alih-alih mengandalkan pupuk kimia sintetis, agroekologi berupaya memaksimalkan siklus alami unsur hara melalui penggunaan kompos, pupuk kandang, dan tanaman penutup tanah. Tujuannya adalah membangun kesuburan tanah dari dalam, mengurangi ketergantungan pada input eksternal, dan meminimalkan polusi. Kedua, keanekaragaman hayati. Sistem agroekologi mendorong diversifikasi dalam berbagai tingkatan: dari penanaman banyak jenis tanaman (polikultur) hingga integrasi hewan ternak (agroforestri). Keanekaragaman ini tidak hanya meningkatkan produktivitas dan ketahanan terhadap hama penyakit, tetapi juga menciptakan ekosistem pertanian yang lebih stabil dan sehat. Ketiga, sinergi dan interaksi. Prinsip ini menekankan pentingnya hubungan timbal balik antara berbagai komponen dalam ekosistem pertanian. Misalnya, penanaman kacang-kacangan bersama jagung dapat memberikan nitrogen bagi jagung, sementara jagung memberikan struktur penyangga bagi kacang-kacangan. Interaksi ini menciptakan efisiensi dan stabilitas yang tidak dapat dicapai dalam monokultur. Keempat, keterlibatan sosial dan pengetahuan lokal. Agroekologi mengakui bahwa petani bukan sekadar produsen, tetapi juga inovator yang memiliki pengetahuan mendalam tentang lingkungan mereka. Oleh karena itu, pendekatan ini mendorong partisipasi petani dalam penelitian dan pengambilan keputusan, serta menghargai kearifan lokal yang telah diwariskan secara turun-temurun. Terakhir, ketahanan dan adaptasi. Sistem agroekologi dirancang untuk menjadi tangguh menghadapi perubahan iklim dan guncangan ekonomi. Dengan mengandalkan keanekaragaman, sistem ini lebih mampu menahan serangan hama, kekeringan, atau fluktuasi pasar, memastikan ketahanan pangan jangka panjang bagi masyarakat.',
        videoUrl: 'https://youtu.be/rxO86f5b8F0?si=vKgn7o91NKZinx3B',
        videoLinkText: 'Video: Prinsip Dasar Agroekologi',
        status: 'not-started',
      },
      {
        id: '1.3',
        name: 'Jenis-jenis Pertanian',
        description: 'Mengenal berbagai kategori pertanian tradisional, modern, organik, hidroponik, dan akuaponik.',
        fullContent: 'Pertanian memiliki berbagai kategori yang berbeda sesuai dengan metode dan teknologi yang digunakan. Pertanian tradisional mengandalkan cara-cara turun-temurun dengan peralatan sederhana serta ketergantungan pada kondisi alam. Pertanian modern memanfaatkan teknologi, mesin, serta inovasi sains untuk meningkatkan produktivitas dan efisiensi. Pertanian organik menekankan pada penggunaan bahan alami tanpa pestisida dan pupuk kimia sintetis demi menjaga kesehatan tanah dan lingkungan. Hidroponik adalah metode bercocok tanam tanpa tanah dengan memanfaatkan larutan nutrisi pada media tanam tertentu, sedangkan akuaponik menggabungkan hidroponik dengan budidaya ikan, di mana limbah ikan menjadi nutrisi bagi tanaman dan tanaman membantu menyaring air untuk ikan',
        videoUrl: 'https://youtu.be/EjnUChBS450?si=JXSwZl1y5pmaWx6g', 
        videoLinkText: 'Video: Ragam Jenis Pertanian', 
        status: 'not-started',
      },
      {
        id: '1.4',
        name: 'Siklus Tanaman',
        description: 'Mengenal siklus tanaman mulai dari benih hingga panen.',
        fullContent: 'Siklus hidup tanaman berlangsung melalui tahapan yang saling berkaitan dan berulang, dimulai dari perkecambahan saat biji menyerap air (imbibisi), enzim aktif, kulit biji pecah, lalu muncul radikula (akar pertama) dan plumula (calon batang dan daun). Setelah itu masuk ke fase pertumbuhan vegetatif, ditandai dengan perkembangan akar yang semakin panjang untuk menyerap air dan mineral, batang yang menguat, serta daun yang semakin lebar untuk melakukan fotosintesis sebagai sumber energi. Ketika tanaman mencapai kematangan, dimulailah fase reproduktif atau generatif, yaitu pembentukan bunga yang berfungsi sebagai alat reproduksi. Pada tahap ini terjadi penyerbukan (pollen dari benang sari menempel ke kepala putik) yang dapat dibantu oleh angin, air, atau hewan. Selanjutnya, pembuahan berlangsung saat sel sperma dari serbuk sari membuahi sel telur di bakal biji, membentuk zigot yang berkembang menjadi embrio di dalam biji. Bunga kemudian berkembang menjadi buah yang melindungi biji, sementara biji mengalami pematangan hingga siap untuk disebarkan melalui angin, air, hewan, atau manusia. Setelah biji tersebar dan menemukan lingkungan yang sesuai, siklus hidup tanaman dimulai kembali dari awal dengan perkecambahan.',
        videoUrl: 'https://youtu.be/qflTCWocfbQ?si=mdN5ohJiLidFsZse',
        videoLinkText: 'Video: Siklus Hidup Tanaman',
        status: 'not-started',
      },
      // Bab 2: Tanah & Media Tanam
      {
        id: '2.1',
        name: 'Komposisi dan Sifat Tanah',
        description: 'Pelajari unsur hara, pH, jenis tanah, dan tekstur tanah.',
        fullContent: 'Tanah terbentuk dari campuran berbagai komponen yang menjadi media utama bagi pertumbuhan tanaman. Secara umum, komposisi tanah terdiri dari bahan mineral (sekitar 45%) yang berasal dari pelapukan batuan dan menjadi sumber unsur hara, bahan organik (sekitar 5%) yang berasal dari sisa-sisa makhluk hidup dan berperan meningkatkan kesuburan, air (25%) yang dibutuhkan tanaman untuk proses metabolisme, serta udara (25%) yang menyediakan oksigen bagi akar dan organisme tanah. Dari komposisi ini muncul berbagai sifat tanah, di antaranya sifat fisik seperti tekstur (perbandingan pasir, debu, dan liat), struktur (pengikatan partikel membentuk gumpalan), porositas (kemampuan menyimpan dan meloloskan air), serta warna tanah yang dapat mencerminkan kandungan bahan organik dan mineral. Sifat kimia tanah meliputi pH (tingkat keasaman atau kebasaan tanah), kandungan unsur hara makro dan mikro, serta kapasitas tukar kation yang menentukan kemampuan tanah menahan unsur hara. Sementara itu, sifat biologi tanah dipengaruhi oleh keberadaan organisme hidup seperti bakteri, cacing, jamur, dan mikroba yang berperan penting dalam dekomposisi bahan organik dan menjaga kesuburan tanah.',
        videoUrl: 'https://youtu.be/Wwmija4RA6Y?si=eKAA01-91ojE4-E5',
        videoLinkText: 'Video: Mengenal Komposisi dan Sifat Tanah',
        status: 'not-started',
      },
      {
        id: '2.2',
        name: 'Cara Mengukur pH & Kesuburan Tanah',
        description: 'Pahami cara menentukan kadar keasaman dan nutrisi tanah.',
        fullContent: 'Mengukur pH dan kesuburan tanah dapat dilakukan dengan beberapa cara sederhana maupun menggunakan alat khusus. Untuk pH tanah, cara paling praktis adalah memakai pH meter digital atau kertas lakmus yang ditempelkan pada larutan tanah (campuran tanah dengan air suling). Tanah dengan pH 6–7 umumnya ideal bagi sebagian besar tanaman karena tidak terlalu asam maupun basa. Alternatif lain adalah uji cairan indikator yang berubah warna sesuai tingkat keasaman. Sedangkan untuk kesuburan tanah, dapat diuji secara fisik maupun kimia. Secara fisik, tanah yang subur biasanya berwarna gelap (kaya bahan organik), gembur, memiliki pori-pori cukup, dan tidak terlalu padat. Secara kimia, kesuburan bisa diperiksa dengan soil test kit atau uji laboratorium yang mengukur kandungan unsur hara penting seperti nitrogen (N), fosfor (P), dan kalium (K), serta kadar bahan organik. Ada juga metode uji tanaman indikator, yaitu menanam tanaman tertentu dan mengamati pertumbuhannya sebagai gambaran kesuburan tanah.',
        videoUrl: 'https://youtu.be/_nE9UIfr3WI?si=yv1nJV5qSt4M1SlV',
        videoLinkText: 'Video: Cara Mengukur pH dan Kesuburan Tanah',
        status: 'not-started',
      },
      {
        id: '2.3',
        name: 'Pupuk Organik dan Anorganik',
        description: 'Mengenal perbedaan yang mendasar antara pupuk organik dan anorganik.',
        fullContent: 'Pupuk organik dan anorganik memiliki perbedaan dalam asal, kandungan, serta dampaknya bagi tanah dan tanaman. Pupuk organik berasal dari bahan alami seperti kompos, pupuk kandang, dan sisa tanaman, kandungan haranya relatif rendah tetapi lengkap, dilepas secara perlahan, serta mampu memperbaiki struktur tanah dan menjaga keseimbangan ekosistem. Sebaliknya, pupuk anorganik diproduksi secara kimia dengan kandungan unsur hara tinggi dan spesifik sehingga cepat diserap tanaman serta menghasilkan pertumbuhan yang lebih instan. Namun, penggunaan berlebihan pupuk anorganik dapat merusak struktur tanah, menurunkan kesuburan jangka panjang, dan mencemari lingkungan. Karena itu, penggunaan pupuk idealnya disesuaikan dengan kebutuhan, bahkan dikombinasikan agar produktivitas tetap terjaga sekaligus keberlanjutan lahan tetap terpelihara.',
        videoUrl: 'https://youtu.be/j0pqjHv8Cvk?si=J-uBZ_2uidLrSH0b',
        videoLinkText: 'Video: Perbedaan Pupuk Organik dan Anorganik',
        status: 'not-started',
      },
      {
        id: '2.4',
        name: 'Media Tanam Alternatif',
        description: 'Pelajari metode budidaya modern dengan cocopeat, rockwool, dan sistem hidroponik.',
        fullContent: 'Metode budidaya modern memanfaatkan media tanam alternatif dan teknologi untuk meningkatkan efisiensi serta hasil produksi. Cocopeat, yaitu serbuk halus dari sabut kelapa, memiliki daya serap air tinggi, sirkulasi udara baik, serta ramah lingkungan sehingga cocok untuk berbagai tanaman hortikultura. Rockwool, yang terbuat dari pemanasan batuan basalt hingga mencair lalu dipintal menjadi serat, mampu menahan air sekaligus menyediakan oksigen bagi akar, sehingga sering digunakan dalam pembibitan dan hidroponik. Sementara itu, sistem hidroponik adalah teknik bercocok tanam tanpa tanah dengan memanfaatkan larutan nutrisi yang diberikan langsung ke akar melalui media seperti cocopeat, rockwool, atau perlite. Metode ini memungkinkan pertumbuhan tanaman lebih cepat, penggunaan air lebih hemat, serta hasil panen lebih bersih dan terkontrol, sehingga sangat sesuai untuk pertanian modern di lahan sempit atau perkotaan.',
        videoUrl: 'https://youtu.be/YeLvkjhQThg?si=Zcil2LPRKj8VDu_l',
        videoLinkText: 'Video: Media Tanam Alternatif',
        status: 'not-started',
      },
      // Bab 3: Pengairan & Pemupukan
      {
        id: '3.1',
        name: 'Teknik Irigasi',
        description: 'Pelajari berbagai metode penyiraman efisien seperti irigasi tetes, sprinkler, dan fertigasi.',
        fullContent: 'Metode penyiraman efisien memanfaatkan teknologi agar penggunaan air lebih hemat, tepat sasaran, dan mendukung pertumbuhan tanaman optimal. Irigasi tetes menyalurkan air langsung ke pangkal tanaman melalui pipa kecil atau selang berlubang sehingga mengurangi penguapan dan cocok untuk lahan kering. Sprinkler bekerja dengan menyemprotkan air seperti hujan buatan melalui nozel bertekanan, efektif untuk area luas dan merata, meski berpotensi lebih boros air dibanding tetes. Fertigasi adalah kombinasi irigasi dan pemupukan, di mana pupuk larut dicampur dalam air lalu dialirkan ke tanaman melalui sistem tetes atau sprinkler, sehingga nutrisi terserap lebih efisien. Dengan penerapan metode ini, petani dapat menghemat air, mengurangi biaya, meningkatkan hasil panen, serta menjaga keberlanjutan lahan pertanian.',
        videoUrl: 'https://youtu.be/MWCXYILrW3A?si=VQYNk5jCmIb-svCh',
        videoLinkText: 'Video: Teknik Irigasi Modern',
        status: 'not-started',
      },
      {
        id: '3.2',
        name: 'Manajemen Kebutuhan Air Tanaman',
        description: 'Kuasai cara menghitung kebutuhan air harian tanaman.',
        fullContent: 'Manajemen kebutuhan air tanaman adalah upaya mengatur ketersediaan dan pemanfaatan air agar sesuai dengan tahap pertumbuhan dan jenis tanaman yang dibudidayakan. Air berperan penting dalam proses fotosintesis, penyerapan unsur hara, serta menjaga turgor sel untuk pertumbuhan. Kebutuhan air tiap tanaman berbeda-beda, dipengaruhi oleh faktor iklim, jenis tanah, umur tanaman, dan sistem budidaya yang digunakan. Pada tahap awal pertumbuhan, tanaman umumnya memerlukan air lebih banyak untuk mendukung pembentukan akar dan daun, sedangkan pada fase generatif dibutuhkan keseimbangan agar bunga dan buah tidak mudah rontok. Pengelolaan air dapat dilakukan dengan pemilihan metode irigasi yang tepat seperti tetes, sprinkler, atau fertigasi, serta memantau kelembaban tanah menggunakan sensor atau indikator sederhana agar penyiraman tidak berlebihan maupun kekurangan. Dengan manajemen air yang baik, efisiensi penggunaan air dapat ditingkatkan, biaya produksi berkurang, serta produktivitas tanaman dan keberlanjutan lahan dapat terjaga.',
        videoUrl: 'https://youtu.be/UEMmxFwPzag?si=wyJI2S8ctIdECaGw',
        videoLinkText: 'Video: Manajemen Kebutuhan Air Tanaman',
        status: 'not-started',
      },
      {
        id: '3.3',
        name: 'Pupuk Dasar & Pemupukan Berimbang',
        description: 'Pahami pentingnya pupuk dasar dan cara menerapkan pemupukan berimbang.',
        fullContent: 'Pupuk dasar dan pemupukan berimbang merupakan dua konsep penting dalam menjaga kesuburan tanah dan produktivitas tanaman. Pupuk dasar adalah pupuk yang diberikan sebelum atau saat tanam, biasanya berupa pupuk organik seperti kompos, pupuk kandang, maupun pupuk anorganik tertentu yang berfungsi memperbaiki struktur tanah, menambah cadangan unsur hara, serta mempersiapkan lahan agar siap mendukung pertumbuhan awal tanaman. Sementara itu, pemupukan berimbang adalah pemberian pupuk dengan memperhatikan jenis, jumlah, waktu, dan cara yang tepat sesuai kebutuhan tanaman dan kondisi tanah. Konsep ini menekankan keseimbangan unsur hara makro seperti nitrogen, fosfor, dan kalium, serta unsur mikro seperti magnesium, kalsium, dan seng agar tidak terjadi kelebihan atau kekurangan. Dengan penerapan pupuk dasar yang tepat serta pemupukan berimbang secara berkelanjutan, tanaman dapat tumbuh optimal, tanah tetap subur, hasil panen meningkat, dan risiko pencemaran lingkungan dapat diminimalkan.',
        videoUrl: 'https://youtu.be/3GPXuX7-kMw?si=umVaCsBSNipf2Gdd',
        videoLinkText: 'Video: Panduan Pemupukan Berimbang',
        status: 'not-started',
      },
      {
        id: '3.4',
        name: 'Kompos & Pupuk Hijau',
        description: 'Panduan lengkap membuat kompos dari limbah organik dan cara memanfaatkan pupuk hijau.',
        fullContent: 'Kompos dan pupuk hijau adalah dua jenis pupuk organik yang berfungsi meningkatkan kesuburan tanah secara alami. Kompos dibuat dari proses penguraian bahan organik seperti sisa tanaman, dedaunan, jerami, atau kotoran hewan dengan bantuan mikroorganisme hingga menjadi bahan yang lebih stabil dan mudah diserap tanaman. Kompos bermanfaat memperbaiki struktur tanah, meningkatkan kandungan bahan organik, memperbaiki daya simpan air, serta menambah unsur hara yang dilepaskan secara perlahan. Pupuk hijau adalah pupuk yang berasal dari tanaman tertentu, seperti kacang-kacangan atau leguminosa, yang ditanam lalu dibenamkan ke dalam tanah saat masih muda atau setelah berbunga. Pupuk hijau berfungsi menambah unsur nitrogen melalui simbiosis bakteri Rhizobium, memperbaiki aerasi tanah, serta meningkatkan aktivitas biologi tanah. Penggunaan kompos dan pupuk hijau secara berkelanjutan dapat menjaga kesuburan tanah, mengurangi ketergantungan pada pupuk kimia, dan mendukung pertanian yang ramah lingkungan.',
        videoUrl: 'https://youtu.be/X_-G8VMB65k?si=DhL1I09yhCxCHZwt',
        videoLinkText: 'Video: Cara Membuat Kompos dan Pupuk Hijau',
        status: 'not-started',
      },
      // Bab 4: Budidaya Tanaman
      {
        id: '4.1',
        name: 'Cara Memilih Benih Berkualitas',
        description: 'Pelajari kriteria benih unggul dan cara menguji daya kecambah.',
        fullContent: 'Benih berkualitas adalah benih yang memiliki mutu genetik, fisiologis, fisik, dan kesehatan yang baik sehingga mampu tumbuh menjadi tanaman yang sehat, seragam, serta menghasilkan produktivitas tinggi. Benih yang baik biasanya memiliki daya kecambah tinggi, murni dari varietas unggul, bersih dari kotoran atau campuran, bebas dari hama penyakit, serta memiliki ukuran dan warna seragam. Cara memilih benih berkualitas dapat dilakukan dengan memperhatikan label atau sertifikasi resmi dari lembaga benih, karena menunjukkan benih tersebut sudah melalui uji standar mutu. Selain itu, benih dapat dipilih berdasarkan umur simpan yang masih segar, tidak keriput, tidak cacat, serta tidak berbau apek atau lembap. Untuk benih yang dibeli dalam kemasan, penting memperhatikan tanggal kadaluwarsa dan kondisi penyimpanan. Dengan memilih benih yang berkualitas, peluang keberhasilan pertumbuhan tanaman akan lebih tinggi, pertumbuhan lebih seragam, dan hasil panen lebih optimal.',
        videoUrl: 'https://youtu.be/5NozchLnd5s?si=3hp8T89wAF-AtkoQ',
        videoLinkText: 'Video: Cara Memilih Benih Unggul',
        status: 'not-started',
      },
      {
        id: '4.2',
        name: 'Teknik Penyemaian & Transplantasi',
        description: 'Kuasai metode penyemaian di polybag, tray, dan cara memindahkan bibit ke lahan tanam.',
        fullContent: 'Teknik penyemaian dan transplantasi merupakan tahap awal yang penting dalam budidaya tanaman untuk memastikan pertumbuhan yang sehat dan hasil panen yang optimal. Penyemaian dilakukan dengan menanam benih pada media semai seperti tray, polybag kecil, atau bedengan yang berisi campuran tanah gembur, pupuk organik, serta media tambahan seperti pasir atau cocopeat. Benih ditanam pada kedalaman sesuai ukurannya, kemudian dijaga kelembaban dan suhunya agar dapat berkecambah dengan baik. Selama penyemaian, perawatan meliputi penyiraman secukupnya, pengendalian hama dan penyakit, serta pemberian naungan agar bibit tidak mudah stres. Setelah bibit memiliki daun sejati dan akar cukup kuat, dilakukan transplantasi atau pemindahan ke lahan tanam utama. Proses ini sebaiknya dilakukan pagi atau sore hari untuk mengurangi penguapan, dengan cara mencabut bibit secara hati-hati agar akar tidak rusak, lalu menanamnya di lubang tanam yang telah dipersiapkan dengan tanah gembur dan pupuk dasar. Dengan penerapan teknik penyemaian dan transplantasi yang tepat, tanaman akan tumbuh seragam, lebih tahan terhadap stres lingkungan, dan berpotensi menghasilkan panen yang lebih baik.',
        videoUrl: 'https://youtu.be/InigySoP3xA?si=yDbpPRWQksJCAOC5',
        videoLinkText: 'Video: Panduan Penyemaian dan Transplantasi',
        status: 'not-started',
      },
      {
        id: '4.3',
        name: 'Perawatan Tanaman',
        description: 'Panduan lengkap perawatan tanaman.',
        fullContent: 'Perawatan tanaman adalah rangkaian kegiatan yang dilakukan setelah tanam agar pertumbuhan berjalan optimal hingga masa panen. Perawatan ini mencakup beberapa aspek penting, antara lain penyiraman yang disesuaikan dengan kebutuhan air tiap fase pertumbuhan tanaman, penyiangan untuk membersihkan gulma yang bersaing memperebutkan unsur hara, penyiangan biasanya dilakukan secara manual maupun menggunakan alat sederhana. Pemupukan dilakukan secara berkala baik dengan pupuk organik maupun anorganik sesuai kebutuhan tanaman, dengan prinsip berimbang agar tidak terjadi kelebihan atau kekurangan hara. Pengendalian hama dan penyakit dilakukan melalui metode mekanis, biologis, maupun kimiawi agar serangan tidak merusak tanaman. Selain itu, beberapa tanaman juga memerlukan kegiatan pendukung seperti pemangkasan untuk merangsang pertumbuhan tunas baru, pemasangan ajir atau penopang agar tanaman tidak roboh, serta penjarangan buah atau anakan agar pertumbuhan lebih maksimal. Dengan perawatan yang baik dan berkesinambungan, tanaman dapat tumbuh sehat, produktivitas meningkat, serta kualitas hasil panen lebih terjamin.',
        videoUrl: 'https://youtu.be/HPO10szS3Mc?si=1EG6lpWuaMlx7MUm',
        videoLinkText: 'Video: Perawatan Tanaman',
        status: 'not-started',
      },
      {
        id: '4.4',
        name: 'Panen & Pascapanen',
        description: 'Pelajari indikator panen yang tepat, teknik panen, dan penanganan pascapanen.',
        fullContent: 'Panen dan pascapanen merupakan tahap akhir dalam budidaya tanaman yang menentukan kualitas hasil produksi. Panen adalah kegiatan memanen hasil tanaman pada waktu yang tepat, sesuai dengan umur fisiologis maupun ciri-ciri visual seperti perubahan warna, ukuran, atau tekstur yang menunjukkan kematangan optimal. Teknik panen harus dilakukan dengan hati-hati menggunakan alat yang sesuai agar tidak merusak bagian tanaman maupun hasilnya. Setelah panen, dilakukan penanganan pascapanen yang meliputi sortasi atau pemilahan berdasarkan ukuran dan kualitas, pembersihan dari kotoran, pengemasan dengan bahan yang tepat, serta penyimpanan pada suhu dan kelembaban yang sesuai untuk memperpanjang daya simpan. Pada komoditas tertentu juga dilakukan proses pengolahan seperti pengeringan, pendinginan, atau pengalengan agar nilai tambah produk meningkat. Pengelolaan panen dan pascapanen yang baik dapat mengurangi kehilangan hasil, menjaga mutu, serta meningkatkan nilai jual produk pertanian di pasaran.',
        videoUrl: 'https://youtu.be/ExUtO_IOtms?si=4OPMgA3tXKkAZwjk',
        videoLinkText: 'Video: Panen dan Penanganan Pascapanen',
        status: 'not-started',
      },
      // Bab 5: Hama & Penyakit
      {
        id: '5.1',
        name: 'Identifikasi Hama Utama',
        description: 'Mengenal berbagai jenis hama seperti serangga, tungau, dan keong serta gejala serangannya pada tanaman.',
        fullContent: 'Hama adalah salah satu tantangan terbesar dalam pertanian. Modul ini akan membantu Anda mengidentifikasi hama-hama utama yang sering menyerang tanaman, seperti ulat, kutu daun, belalang, dan tungau. Anda akan belajar mengenali gejala serangan mereka untuk mengambil tindakan pencegahan atau pengendalian yang cepat.',
        videoUrl: 'https://www.youtube.com/watch?v=e1X6L97t7S8',
        videoLinkText: 'Video: Identifikasi Hama Utama',
        status: 'not-started',
      },
      {
        id: '5.2',
        name: 'Penyakit Tanaman',
        description: 'Pahami penyakit yang disebabkan oleh jamur, bakteri, dan virus.',
        fullContent: 'Penyakit tanaman dapat menyebabkan kerugian besar. Modul ini membahas berbagai penyakit yang disebabkan oleh jamur, bakteri, dan virus. Anda akan belajar cara mencegah penyebarannya dengan menjaga kebersihan lahan, rotasi tanam, dan memilih varietas yang tahan penyakit.',
        videoUrl: 'https://www.youtube.com/watch?v=fD14Hl_fB5g',
        videoLinkText: 'Video: Mengenal Penyakit Tanaman',
        status: 'not-started',
      },
      {
        id: '5.3',
        name: 'Pengendalian Hayati',
        description: 'Manfaatkan predator alami dan musuh alami hama untuk mengendalikan populasi hama.',
        fullContent: 'Pengendalian hayati adalah metode ramah lingkungan yang menggunakan musuh alami hama untuk mengendalikan populasinya. Modul ini akan memperkenalkan Anda pada predator seperti kepik dan laba-laba, serta parasitoid yang dapat membantu menjaga ekosistem pertanian Anda tetap seimbang tanpa menggunakan bahan kimia.',
        videoUrl: 'https://www.youtube.com/watch?v=9P-y-S1hFv0',
        videoLinkText: 'Video: Teknik Pengendalian Hayati',
        status: 'not-started',
      },
      {
        id: '5.4',
        name: 'Pestisida Nabati dan Kimia',
        description: 'Pelajari cara membuat pestisida alami dan penggunaan pestisida kimia yang aman.',
        fullContent: 'Modul ini membandingkan pestisida nabati (alami) dan kimia. Anda akan belajar cara membuat pestisida nabati dari bahan seperti bawang putih dan cabai. Selain itu, modul ini juga akan membahas cara penggunaan pestisida kimia yang aman, termasuk dosis yang tepat, waktu aplikasi, dan alat pelindung diri (APD) yang diperlukan.',
        videoUrl: 'https://www.youtube.com/watch?v=qg9bW7kX_f0',
        videoLinkText: 'Video: Mengenal Pestisida Nabati dan Kimia',
        status: 'not-started',
      },
      // Bab 6: Teknologi Pertanian
      {
        id: '6.1',
        name: 'Pertanian Presisi',
        description: 'Gunakan data dan teknologi sensor untuk mengoptimalkan penggunaan air, pupuk, dan pestisida.',
        fullContent: 'Pertanian presisi adalah pendekatan modern yang menggunakan data dan teknologi untuk mengelola variasi dalam lahan pertanian. Modul ini membahas bagaimana sensor tanah, drone, dan sistem GPS digunakan untuk mengoptimalkan penggunaan sumber daya, meningkatkan produktivitas, dan mengurangi dampak lingkungan.',
        videoUrl: 'https://www.youtube.com/watch?v=yWk_yD3Dk6Y',
        videoLinkText: 'Video: Pertanian Presisi',
        status: 'not-started',
      },
      {
        id: '6.2',
        name: 'Smart Farming',
        description: 'Kendalikan pertanian Anda dari jarak jauh dengan sensor, drone, dan Internet of Things (IoT).',
        fullContent: 'Smart farming adalah evolusi pertanian presisi yang lebih luas, menggunakan Internet of Things (IoT) untuk menghubungkan perangkat dan sensor di lahan Anda. Anda akan belajar cara memantau kondisi lahan secara real-time, mengontrol sistem irigasi, dan mengotomatisasi tugas-tugas pertanian melalui aplikasi di ponsel Anda.',
        videoUrl: 'https://www.youtube.com/watch?v=7VdG0p-N6Wc',
        videoLinkText: 'Video: Smart Farming',
        status: 'not-started',
      },
      {
        id: '6.3',
        name: 'Greenhouse & Vertical Farming',
        description: 'Kenali sistem pertanian terkontrol di dalam greenhouse dan manfaatkan ruang vertikal.',
        fullContent: 'Greenhouse dan vertical farming adalah solusi untuk mengatasi tantangan ruang dan iklim. Modul ini menjelaskan bagaimana greenhouse menciptakan lingkungan terkontrol yang ideal untuk pertumbuhan tanaman. Anda juga akan mempelajari vertical farming, yang memungkinkan budidaya di gedung bertingkat, sangat cocok untuk pertanian urban.',
        videoUrl: 'https://www.youtube.com/watch?v=T6s8y0f4qOQ',
        videoLinkText: 'Video: Greenhouse dan Vertical Farming',
        status: 'not-started',
      },
      {
        id: '6.4',
        name: 'Mekanisasi Pertanian',
        description: 'Manfaatkan mesin modern seperti traktor dan alat tanam untuk meningkatkan efisiensi dan produktivitas.',
        fullContent: 'Mekanisasi pertanian adalah penggunaan mesin untuk mengotomatisasi tugas-tugas pertanian. Modul ini akan memperkenalkan Anda pada berbagai alat dan mesin modern, dari traktor dan mesin pembajak hingga alat tanam dan pemanen. Mekanisasi dapat meningkatkan efisiensi kerja, menghemat waktu, dan mengurangi biaya tenaga kerja.',
        videoUrl: 'https://www.youtube.com/watch?v=sS5E6v_eB_0',
        videoLinkText: 'Video: Mekanisasi Pertanian',
        status: 'not-started',
      },
      // Bab 7: Pertanian Berkelanjutan
      {
        id: '7.1',
        name: 'Pertanian Organik & Ramah Lingkungan',
        description: 'Pahami prinsip dasar pertanian organik, tanpa bahan kimia sintesis, untuk menjaga kesehatan lingkungan.',
        fullContent: 'Pertanian organik berfokus pada kesehatan tanah, ekosistem, dan manusia. Modul ini menjelaskan prinsip-prinsip utama pertanian organik, seperti penggunaan pupuk alami, pengendalian hama hayati, dan rotasi tanaman. Anda akan memahami bagaimana pertanian organik dapat menjaga kesehatan lingkungan dan menghasilkan produk yang lebih aman.',
        videoUrl: 'https://www.youtube.com/watch?v=sR8j31_54lY',
        videoLinkText: 'Video: Pertanian Organik',
        status: 'not-started',
      },
      {
        id: '7.2',
        name: 'Agroforestri',
        description: 'Pelajari sistem pertanian yang mengintegrasikan pohon dengan tanaman atau ternak.',
        fullContent: 'Agroforestri adalah sistem pertanian yang menggabungkan pohon, tanaman pangan, dan/atau hewan ternak di lahan yang sama. Modul ini membahas bagaimana agroforestri dapat menciptakan ekosistem yang seimbang, meningkatkan keanekaragaman hayati, mencegah erosi tanah, dan memberikan manfaat ekonomis jangka panjang.',
        videoUrl: 'https://www.youtube.com/watch?v=nC6oY07G3A0',
        videoLinkText: 'Video: Sistem Agroforestri',
        status: 'not-started',
      },
      {
        id: '7.3',
        name: 'Konservasi Tanah & Air',
        description: 'Terapkan metode seperti terasering dan irigasi efisien untuk melindungi sumber daya tanah dan air.',
        fullContent: 'Konservasi sumber daya adalah kunci keberlanjutan. Modul ini mengajarkan metode praktis untuk melindungi tanah dari erosi, seperti terasering di lahan miring dan penanaman tanaman penutup tanah. Anda juga akan belajar teknik irigasi efisien yang menjaga ketersediaan air dan mengurangi pemborosan.',
        videoUrl: 'https://www.youtube.com/watch?v=6iBw5yXg0t8',
        videoLinkText: 'Video: Konservasi Tanah dan Air',
        status: 'not-started',
      },
      {
        id: '7.4',
        name: 'Pertanian Urban',
        description: 'Manfaatkan lahan terbatas di perkotaan untuk budidaya sayuran di atap, vertikal, atau komunitas.',
        fullContent: 'Pertanian urban menawarkan solusi kreatif untuk ketahanan pangan di kota. Modul ini memperkenalkan Anda pada berbagai teknik pertanian urban, seperti berkebun di atap, sistem vertikal, dan kebun komunitas. Anda akan belajar cara memanfaatkan ruang terbatas untuk menanam sayuran dan buah-buahan segar.',
        videoUrl: 'https://www.youtube.com/watch?v=2_915F6z5u0',
        videoLinkText: 'Video: Pertanian Urban',
        status: 'not-started',
      },
      // Bab 8: Ekonomi & Kewirausahaan
      {
        id: '8.1',
        name: 'Manajemen Usaha Tani',
        description: 'Kelola keuangan, produksi, dan sumber daya manusia untuk bisnis pertanian yang profitable.',
        fullContent: 'Menjalankan usaha tani yang sukses membutuhkan manajemen yang baik. Modul ini membahas dasar-dasar manajemen, termasuk perencanaan produksi, pengelolaan keuangan (pencatatan biaya dan pendapatan), dan manajemen sumber daya manusia. Anda akan belajar cara membuat rencana bisnis sederhana dan menganalisis profitabilitas usaha Anda.',
        videoUrl: 'https://www.youtube.com/watch?v=b-r7VzX8CgA',
        videoLinkText: 'Video: Manajemen Usaha Tani',
        status: 'not-started',
      },
      {
        id: '8.2',
        name: 'Rantai Distribusi Hasil Pertanian',
        description: 'Pahami alur distribusi dari petani ke konsumen, termasuk pasca panen dan logistik.',
        fullContent: 'Rantai distribusi adalah jalur perjalanan produk dari lahan ke konsumen. Modul ini mengupas alur distribusi hasil pertanian, termasuk peran tengkulak, pasar tradisional, supermarket, dan distributor. Anda akan memahami bagaimana efisiensi logistik dan penanganan pascapanen memengaruhi harga dan kualitas produk.',
        videoUrl: 'https://www.youtube.com/watch?v=sLhC0n7Q3gU',
        videoLinkText: 'Video: Rantai Distribusi Pertanian',
        status: 'not-started',
      },
      {
        id: '8.3',
        name: 'Branding & Pemasaran Produk Pertanian',
        description: 'Bangun merek produk Anda dan pelajari strategi pemasaran modern, termasuk melalui media sosial.',
        fullContent: 'Memasarkan produk Anda secara efektif adalah kunci kesuksesan. Modul ini membahas cara membangun merek produk pertanian Anda, membuat kemasan yang menarik, dan menggunakan strategi pemasaran modern, seperti pemasaran digital dan media sosial, untuk menjangkau target pasar yang lebih luas.',
        videoUrl: 'https://www.youtube.com/watch?v=n4P82s7bU0c',
        videoLinkText: 'Video: Branding dan Pemasaran Pertanian',
        status: 'not-started',
      },
      {
        id: '8.4',
        name: 'Digitalisasi Pertanian',
        description: 'Manfaatkan platform digital, komersial digital, dan aplikasi pertanian untuk memperluas jangkauan pasar.',
        fullContent: 'Era digital membuka peluang baru bagi petani. Modul ini menunjukkan bagaimana Anda bisa memanfaatkan platform digital, e-commerce, dan aplikasi pertanian untuk menjual produk secara langsung ke konsumen, mendapatkan informasi pasar terkini, dan meningkatkan efisiensi operasional.',
        videoUrl: 'https://www.youtube.com/watch?v=0G6wN8y2N5A',
        videoLinkText: 'Video: Digitalisasi Pertanian',
        status: 'not-started',
      },
    ]);

    const findModul = () => {
      const modulId = route.params.id;
      const foundModul = modulesData.value.find(m => m.id === modulId);
      if (foundModul) {
        const statusText = getStatusText(foundModul.status);
        modul.value = { ...foundModul, statusText };
      } else {
        router.push('/');
      }
    };

    const getStatusText = (status) => {
      if (status === 'completed') return 'Selesai';
      if (status === 'in-progress') return 'Dalam Proses';
      return 'Belum Mulai';
    };

    onMounted(() => {
      findModul();
    });

    const goBack = () => {
      router.back();
    };

    const completeModul = () => {
      if (modul.value) {
        modul.value.status = 'completed';
        modul.value.statusText = 'Selesai';
        alert(`Selamat! Anda telah menyelesaikan modul "${modul.value.name}".`);
      }
    };

    return {
      modul,
      goBack,
      completeModul,
    };
  },
});
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&display=swap');
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.3/css/all.min.css');

.modul-detail-container {
  padding: 80px 20px 40px;
  max-width: 900px;
  margin: auto;
  font-family: 'Poppins', sans-serif;
  color: #333;
  background-color: #f8fcf9;
  position: relative;
  min-height: 100vh;
}

.back-button-detail {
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

.back-button-detail:hover {
  background-color: #dcedc8;
  transform: translateX(-5px);
  box-shadow: 0 6px 16px rgba(0,0,0,0.1);
}

.content-wrapper {
  background: #ffffff;
  border-radius: 20px;
  padding: 40px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.08);
  animation: fadeIn 0.8s ease-out forwards;
}

.modul-detail-header {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 15px; /* Properti baru: Mengatur jarak antara judul dan lencana */
  margin-bottom: 20px;
}

.modul-detail-title {
  color: #1a5e2f;
  font-family: 'Montserrat', sans-serif;
  font-size: 2.5em;
  font-weight: 700;
  line-height: 1.2;
}

.modul-detail-badge-container {
  /* Margin sebelumnya di sini dihapus karena sudah digantikan oleh 'gap' */
}

.modul-detail-badge {
  font-size: 0.9em;
  font-weight: 600;
  padding: 6px 14px;
  border-radius: 50px;
  color: white;
  text-transform: uppercase;
}

.modul-detail-badge.completed { background-color: #4CAF50; }
.modul-detail-badge.in-progress { background-color: #FFC107; }
.modul-detail-badge.not-started { background-color: #9E9E9E; }

.modul-detail-description {
  font-size: 1.1em;
  color: #555;
  margin-bottom: 30px;
  line-height: 1.6;
}

.video-section, .materi-section {
  margin-bottom: 40px;
  border-left: 5px solid #d2f3d5;
  padding-left: 20px;
}

.section-title {
  font-family: 'Montserrat', sans-serif;
  font-size: 1.8em;
  font-weight: 600;
  color: #2e7d32;
  margin-bottom: 15px;
}

.video-container {
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 30px;
  background-color: #f0f4f2;
  border-radius: 12px;
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.05);
  text-align: center;
}

.video-link {
  font-size: 1.2em;
  font-weight: 600;
  color: #1a5e2f;
  text-decoration: none;
  transition: color 0.3s ease;
  display: flex;
  align-items: center;
  gap: 10px;
}

.video-link:hover {
  color: #2e7d32;
  text-decoration: underline;
}

.materi-text {
  font-size: 1em;
  color: #666;
  line-height: 1.7;
}

.complete-button {
  display: block;
  width: 100%;
  padding: 15px;
  font-size: 1.1em;
  font-weight: 600;
  color: white;
  background-color: #4CAF50;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  transition: background-color 0.3s ease, transform 0.3s ease, box-shadow 0.3s ease;
  margin-top: 30px;
}

.complete-button:hover {
  background-color: #388E3C;
  transform: translateY(-2px);
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.1);
}

.completed-message {
  text-align: center;
  padding: 15px;
  font-size: 1.1em;
  font-weight: 600;
  color: #2e7d32;
  background-color: #e8f5e9;
  border-radius: 10px;
  margin-top: 30px;
}

.completed-message i {
  color: #4CAF50;
  margin-right: 10px;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@media (max-width: 768px) {
  .modul-detail-title {
    font-size: 2em;
  }
  .content-wrapper {
    padding: 20px;
  }
  .video-section, .materi-section {
    padding-left: 10px;
  }
  .back-button-detail {
    top: 15px;
    left: 15px;
  }
}
</style>