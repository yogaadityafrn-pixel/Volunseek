-- --------------------------------------------------------
-- Host:                         127.0.0.1
-- Server version:               8.0.30 - MySQL Community Server - GPL
-- Server OS:                    Win64
-- HeidiSQL Version:             12.1.0.6537
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

-- Dumping structure for table volunseek_db.lowongan
CREATE TABLE IF NOT EXISTS `lowongan` (
  `id` int NOT NULL AUTO_INCREMENT,
  `judul` varchar(100) NOT NULL,
  `posisi` varchar(100) NOT NULL,
  `organisasi` varchar(100) NOT NULL,
  `lokasi` varchar(50) NOT NULL,
  `kategori` varchar(50) NOT NULL,
  `deskripsi` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Dumping data for table volunseek_db.lowongan: ~2 rows (approximately)
INSERT INTO `lowongan` (`id`, `judul`, `posisi`, `organisasi`, `lokasi`, `kategori`, `deskripsi`) VALUES
	(4, 'Mechine Learning Essentials', 'tim dokumentasi', 'Google Developer Surabaya', 'Jakarta', 'Pendidikan', 'Contrary to popular belief, Lorem Ipsum is not simply random text. It has roots in a piece of classical Latin literature from 45 BC, making it over 2000 years old. Richard McClintock, a Latin professor at Hampden-Sydney College in Virginia, looked up one of the more obscure Latin words, consectetur, from a Lorem Ipsum passage, and going through the cites of the word in classical literature, discovered the undoubtable source. Lorem Ipsum comes from sections 1.10.32 and 1.10.33 of "de Finibus Bonorum et Malorum" (The Extremes of Good and Evil) by Cicero, written in 45 BC. This book is a treatise on the theory of ethics, very popular during the Renaissance. The first line of Lorem Ipsum, "Lorem ipsum dolor sit amet..", comes from a line in section 1.10.32.\r\n\r\nThe standard chunk of Lorem Ipsum used since the 1500s is reproduced below for those interested. Sections 1.10.32 and 1.10.33 from "de Finibus Bonorum et Malorum" by Cicero are also reproduced in their exact original form, accompanied by English versions from the 1914 translation by H. Rackham.'),
	(6, 'tim bencana di aceh', 'tim kesehatan', 'untag surabaya', 'Luar Pulau Jawa', 'Lingkungan', 'tim relawan di aceh');

-- Dumping structure for table volunseek_db.pendaftar
CREATE TABLE IF NOT EXISTS `pendaftar` (
  `id` int NOT NULL AUTO_INCREMENT,
  `lowongan_id` int NOT NULL,
  `nama` varchar(100) NOT NULL,
  `whatsapp` varchar(20) NOT NULL,
  `email` varchar(100) NOT NULL,
  `lokasi_user` varchar(100) NOT NULL,
  `pendidikan` varchar(100) NOT NULL,
  `jurusan` varchar(100) NOT NULL,
  `pengalaman` varchar(50) NOT NULL,
  `cv_file` varchar(200) NOT NULL,
  `status` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `lowongan_id` (`lowongan_id`),
  CONSTRAINT `pendaftar_ibfk_1` FOREIGN KEY (`lowongan_id`) REFERENCES `lowongan` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Dumping data for table volunseek_db.pendaftar: ~3 rows (approximately)
INSERT INTO `pendaftar` (`id`, `lowongan_id`, `nama`, `whatsapp`, `email`, `lokasi_user`, `pendidikan`, `jurusan`, `pengalaman`, `cv_file`, `status`) VALUES
	(3, 4, 'YOGA ADITYA FERNANDA', '08819625386', 'yogaaditya@gmail.com', 'surabaya', 'universitas indonesia', 'sistem dan teknologi informasi', 'Freshgraduate', 'arsitektur_dan_organisasi_komputer.pdf', 'Diterima'),
	(4, 4, 'michelle ', '083736227236', 'michelle@gmail.com', 'surabaya', 'universitas indonesia', 'sistem dan teknologi informasi', 'Freshgraduate', 'Essential_of_Management_Information_System.pdf', 'Diterima'),
	(7, 6, 'yoga aditya', '07392392339', 'yogafrnn@gmail.com', 'surabaya', 'universitas indonesia', 'sistem dan teknologi informasi', 'Freshgraduate', 'DESAIN_JARINGAN_KOMPUTER_DAN_KOMUNIKASI_DATA.pdf', 'Diterima');

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
