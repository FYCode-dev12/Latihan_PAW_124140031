-- Query P12 - Febrian Yoel Anggara Saputra (124140031)
-- Basis data: krs_124140031 (A = 1, B = 3)

-- Soal 1.1: tambahkan diri ke mahasiswa, ambil 3 + (A mod 3) = 4 matkul semester 3
INSERT INTO mahasiswa (nim, nama) VALUES ('124140031', 'Febrian Yoel Anggara Saputra');
INSERT INTO krs (mahasiswa_id, matkul_id, semester) VALUES
  (4, 1, 3), (4, 2, 3), (4, 3, 3), (4, 5, 3);

-- Soal 1.2: matkul ber-SKS 3 urut nama, lalu ubah SKS Jaringan Komputer 3 menjadi 2
SELECT * FROM matkul WHERE sks = 3 ORDER BY nama;
SELECT * FROM matkul WHERE kode = 'IF25-21020';
UPDATE matkul SET sks = 2 WHERE kode = 'IF25-21020';
SELECT * FROM matkul WHERE kode = 'IF25-21020';

-- Soal 2.1: KRS lengkap semester 3 dengan JOIN tiga tabel
SELECT mahasiswa.nama AS mahasiswa, matkul.nama AS mata_kuliah, matkul.sks
FROM krs
JOIN mahasiswa ON mahasiswa.id = krs.mahasiswa_id
JOIN matkul ON matkul.id = krs.matkul_id
WHERE krs.semester = 3
ORDER BY mahasiswa.nama, matkul.nama;

-- Soal 2.2: total SKS per mahasiswa di atas 6 + B = 9
SELECT mahasiswa.nama, SUM(matkul.sks) AS total_sks
FROM krs
JOIN mahasiswa ON mahasiswa.id = krs.mahasiswa_id
JOIN matkul ON matkul.id = krs.matkul_id
GROUP BY mahasiswa.nama
HAVING SUM(matkul.sks) > 9
ORDER BY mahasiswa.nama;
