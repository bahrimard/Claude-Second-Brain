---
node_id: met-qa-tim
node_para: resource
title: Tim QA - skill, staffing, pengembangan, motivasi
type: method
status: aktif
source: rekomendasi
updated: 2026-10-30
summary: Empat area kompetensi, menganalisis skill yang dibutuhkan, skills matrix, pendekatan pengembangan, skill memimpin tim, model Tuckman, dan motivator lawan hygiene factor (Herzberg).
part_of: [QA Lead dan manajemen pengujian]
relates: [Project test strategy test approach objective S.M.A.R.T, Test process dan konteks pengujian (planning monitoring completion), Perbaikan proses pengujian (IDEAL TMMi RCA GQM retrospective), PMBOK untuk Project Manager]
---
## Inti
- **Empat area kompetensi**: professional, methodological, social, personal. Semua penting; ISTQB berfokus pada professional karena tiga lainnya tidak spesifik testing.
- Staffing bagian dari planning: turunkan skill yang dibutuhkan dari **test strategy dan konteks proyek**, nilai yang tersedia, catat gap di **skills matrix**.
- Self-study dan training cocok untuk professional dan methodological; untuk **social dan personal, training dan coaching lebih menjanjikan** (umpan balik dan refleksi).
- Skill yang tidak tertutup (single point of failure, skill langka) dicatat sebagai **project risk**.
- Motivasi: **hilangkan faktor demotivasi (hygiene) dan kuatkan motivator.** Test environment yang stabil adalah hygiene factor.
- Untuk QA tunggal, skills matrix berfungsi sebagai **peta kebutuhan bantuan** ke manajemen, bukan hanya penilaian diri.

## Detail
### Empat area **[Silabus]**
| Area | Isi | Contoh |
|---|---|---|
| Professional | Skill tugas khusus | Teknik test, domain bisnis dan teknologi, manajemen proyek |
| Methodological | Skill umum untuk tugas kompleks atau baru | Analitis, konseptual, judgment |
| Social | Komunikasi, kerja sama, konflik (lintas budaya) | Komunikasi, resolusi konflik, adaptabilitas, asertivitas |
| Personal | Kemauan dan kemampuan berkembang | Self-management, tanggung jawab, resiliensi, disiplin, terbuka pada perubahan, kemauan membantu dan belajar, mendelegasikan |

### Skill menurut aktivitas
| Aktivitas | Skill |
|---|---|
| Planning | Pengetahuan konseptual menyusun strategy |
| Monitoring dan control | Manajemen proyek |
| Analysis | Analitis atas test basis dan product risk |
| Design | Teknik test; konseptual untuk environment |
| Implementation | Judgment memilih test; teknis untuk script dan environment |
| Execution | Teknis menjalankan otomasi dan exploratory, mengevaluasi hasil |
| Completion | Mengomunikasikan hasil, tanggung jawab pribadi atas keputusan |

Petunjuk konteks: domain sistem (keahlian bisnis), arsitektur dan teknologi, SDLC. Agile dan testing offsite menuntut social skill lebih tinggi; tim self-organized butuh self-management dan disiplin; test manager di tim hierarkis butuh delegasi; proyek time-critical butuh keandalan dan resiliensi.

### Menilai skill
- Bandingkan skill saat ini dengan yang dibutuhkan, dokumentasikan di skills matrix (`_templates/qa-skills-matrix`).
- Model bantu tim: **Belbin Team Roles**, DISG, PCM; tim efektif butuh beragam tipe kepribadian dan peran.
- Professional dan methodological bisa dinilai lewat **demonstrasi tugas**: menguraikan strategy dan membahas umpan balik, mereview test basis dan menyampaikan temuan, memilih teknik untuk tujuan tertentu, menulis completion report. Juga kredensial, sertifikasi, pengalaman.
- Agile: skill dibutuhkan diidentifikasi lewat retrospective; coach atau mentor menutup gap.

### Mengembangkan skill
| Pendekatan | Isi |
|---|---|
| Training dan edukasi | Kursus terstruktur, in-house, e-learning |
| Self-study | Buku, video, internet |
| Peer learning | Rekan berbagi pengetahuan |
| Mentoring atau coaching | Panduan individu, saran berkelanjutan |
| Training on the job | Campuran self-study, peer, mentoring |

### Memimpin tim
Skill manajemen: planning, monitoring, control, reporting, plus pengetahuan test management. Social dan personal: resiliensi, delegasi, diterima tim, menegaskan kepentingan test, mempromosikan manfaat testing, menyelesaikan konflik. Perekrutan: analisis kondisi sosial dan kerja agar tim cocok.

| Fase Tuckman | Skill pemimpin |
|---|---|
| Forming | Membantu anggota bergabung |
| Storming | Menyelesaikan konflik |
| Norming | Disiplin dan kepemimpinan berorientasi target |
| Performing | Mendelegasikan agar tim bertanggung jawab pribadi |
| Adjourning | Apresiasi dan percaya diri terhadap anggota yang keluar |

### Motivator lawan hygiene (Herzberg)
| Motivators | Hygiene factors |
|---|---|
| Pengakuan dan apresiasi; tanggung jawab dan otonomi (mis. mendefinisikan proses test tim); tugas menantang tetapi dapat dicapai (mis. memilih tool otomasi); pengembangan karier (tester menjadi test manager atau process owner) | Remunerasi layak; kebijakan dan gaya manajemen apresiatif (target realistis, perlindungan dari beban berlebih); kondisi kerja (spesifikasi jelas, test object matang, defect diperbaiki, **test environment stabil**); keselamatan dan kesepakatan dipatuhi; hubungan interpersonal baik |

### Prosedur staffing **[Praktik]**
1. Daftar skill per area dan tingkat yang dibutuhkan per aktivitas.
2. Asesmen: skills matrix, demonstrasi tugas, kredensial, umpan balik.
3. Gap: skill kurang, single point of failure, skill yang bisa dipinjam (developer, BA, ahli eksternal); catat sebagai project risk.
4. Rencana pengembangan sesuai jenis kompetensi, target dan waktu; **waktu belajar adalah effort** ([[Estimasi effort durasi dan biaya pengujian]]).
5. Audit hygiene factor dan rencana motivator.
6. Kenali fase Tuckman dan sesuaikan gaya kepemimpinan.
7. Tinjau di retrospective dan perbarui matrix.
