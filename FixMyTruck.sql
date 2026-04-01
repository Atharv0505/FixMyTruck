-- MySQL dump 10.13  Distrib 8.0.44, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: truck_service_app
-- ------------------------------------------------------
-- Server version	8.0.44

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `appointments`
--

DROP TABLE IF EXISTS `appointments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `appointments` (
  `id` int NOT NULL AUTO_INCREMENT,
  `owner_id` int NOT NULL,
  `brand_id` int NOT NULL,
  `model_id` int NOT NULL,
  `service_id` int NOT NULL,
  `customer_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `customer_phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `customer_email` varchar(120) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `service_date` date NOT NULL,
  `service_time` time NOT NULL,
  `location` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `notes` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  `estimated_cost` decimal(10,2) DEFAULT NULL,
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `staff_remark` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  `created_at` datetime NOT NULL,
  PRIMARY KEY (`id`),
  KEY `owner_id` (`owner_id`),
  KEY `brand_id` (`brand_id`),
  KEY `model_id` (`model_id`),
  KEY `service_id` (`service_id`),
  CONSTRAINT `appointments_ibfk_1` FOREIGN KEY (`owner_id`) REFERENCES `users` (`id`),
  CONSTRAINT `appointments_ibfk_2` FOREIGN KEY (`brand_id`) REFERENCES `truck_brands` (`id`),
  CONSTRAINT `appointments_ibfk_3` FOREIGN KEY (`model_id`) REFERENCES `truck_models` (`id`),
  CONSTRAINT `appointments_ibfk_4` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=32 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `appointments`
--

LOCK TABLES `appointments` WRITE;
/*!40000 ALTER TABLE `appointments` DISABLE KEYS */;
INSERT INTO `appointments` VALUES (1,3,2,2,2,'Zbzhh','373738777','desaivirendra959@gmail.com','2026-03-06','20:12:00','Kop','Test',6200.00,'Completed','Hssh','2026-03-06 14:42:32'),(2,1,2,2,2,'Svbsba','7383288282','desaivirendra959@gmail.com','2026-03-20','20:30:00','Kop','Test',6200.00,'Pending','Vb','2026-03-06 14:59:57'),(3,3,1,1,2,'Atharv','899446985','atharvdesai6304@gmail.com','2026-03-14','14:24:00','Kolhapur','For test',7000.00,'Accepted','','2026-03-06 17:52:27'),(4,3,2,2,2,'Atharv','8999446985','atharvdesai6304@gmail.com','2026-03-21','11:53:00','Kolhapur','for test',15200.00,'Completed','Completed ','2026-03-06 18:23:50'),(5,5,6,13,2,'Shahid','8999446985','ss@gmail.com','2026-03-08','15:59:00','Kolhapur','For test',8700.00,'In Progress','For test','2026-03-07 10:29:53'),(6,3,6,13,2,'Atharv','8999446985','atharvdesai6304@gmail.com','2026-03-15','19:30:00','Kolhapur','This is my first appoinment',17100.00,'Accepted','Take your truck tomorrow.','2026-03-07 20:31:44'),(7,3,1,1,1,'Owner User','9876543210','owner@example.com','2026-02-25','10:00:00','Kolhapur Garage','Regular monthly service',4500.00,'Completed','Oil and filters replaced.','2026-02-20 10:00:00'),(8,4,2,2,2,'Atharv','9876543211','atharvdesai6304@gmail.com','2026-02-28','11:30:00','Kolhapur Garage','Engine making loud noise',8200.00,'Completed','Fixed fuel pump and tuned engine.','2026-02-25 11:00:00'),(9,9,1,1,2,'Ajinkya','9876543212','au@gmail.com','2026-03-01','09:00:00','Kolhapur Garage','Brakes not working properly',12000.00,'Completed','Replaced brake pads and fluid.','2026-02-26 09:00:00'),(10,10,2,2,1,'Sarthak','9876543213','sn@gmail.com','2026-03-05','14:00:00','Kolhapur Garage','General checkup and oil change',5500.00,'In Progress','Waiting for specific brand of oil to arrive.','2026-03-01 14:00:00'),(11,11,1,1,1,'Prasad','9876543214','pk@gmail.com','2026-03-06','15:30:00','Kolhapur Garage','Pre-trip inspection',4800.00,'Completed','Routine check done, truck is good to go.','2026-03-02 10:00:00'),(12,12,2,2,2,'Sairaj','9876543215','ssk@gmail.com','2026-03-07','10:00:00','Kolhapur Garage','Clutch feels loose',9000.00,'Pending',NULL,'2026-03-05 08:00:00'),(13,13,1,1,2,'Sahil','9876543216','sd@gmail.com','2026-03-08','12:00:00','Kolhapur Garage','Suspension issue on left side',7500.00,'Accepted','Scheduled for tomorrow morning.','2026-03-06 12:00:00'),(14,14,2,2,1,'Viraj','9876543217','vp@gmail.com','2026-03-09','09:30:00','Kolhapur Garage','Mileage drop, needs tuning',5000.00,'Pending',NULL,'2026-03-07 10:00:00'),(15,15,1,1,1,'Shiv','9876543218','sg@gmail.com','2026-03-10','16:00:00','Kolhapur Garage','AC not cooling',4500.00,'Pending',NULL,'2026-03-08 09:00:00'),(16,16,2,2,2,'Rushi','9876543219','rr@gmail.com','2026-03-02','11:00:00','Kolhapur Garage','Battery dead, needs replacement',0.00,'Cancelled','Customer cancelled the request.','2026-03-01 08:00:00'),(17,5,1,1,1,'Shahid','9876543205','s@gmail.com','2025-10-15','10:00:00','Kolhapur Garage','Regular monthly service',4500.00,'Completed','Oil and filters replaced.','2025-10-10 10:00:00'),(18,5,2,2,2,'Shahid','9876543205','s@gmail.com','2025-11-20','11:30:00','Kolhapur Garage','Engine making loud noise',8200.00,'Completed','Fixed fuel pump and tuned engine.','2025-11-15 11:00:00'),(19,5,1,1,2,'Shahid','9876543205','s@gmail.com','2025-12-05','09:00:00','Kolhapur Garage','Brakes not working properly',0.00,'Cancelled','Customer cancelled due to trip.','2025-12-01 09:00:00'),(20,5,2,2,1,'Shahid','9876543205','s@gmail.com','2026-01-10','14:00:00','Kolhapur Garage','General checkup and oil change',5500.00,'Completed','All systems checked, topped off fluids.','2026-01-05 14:00:00'),(21,5,1,1,1,'Shahid','9876543205','s@gmail.com','2026-01-25','15:30:00','Kolhapur Garage','Pre-trip inspection',4800.00,'Completed','Routine check done, truck is good to go.','2026-01-20 10:00:00'),(22,5,2,2,2,'Shahid','9876543205','s@gmail.com','2026-02-10','10:00:00','Kolhapur Garage','Clutch feels loose',9000.00,'Completed','Replaced clutch plates completely.','2026-02-05 08:00:00'),(23,5,1,1,2,'Shahid','9876543205','s@gmail.com','2026-02-15','12:00:00','Kolhapur Garage','Suspension issue on left side',0.00,'Cancelled','No show.','2026-02-10 12:00:00'),(24,5,2,2,1,'Shahid','9876543205','s@gmail.com','2026-02-28','09:30:00','Kolhapur Garage','Mileage drop, needs tuning',7500.00,'Completed','Tuned engine and replaced air filter.','2026-02-25 10:00:00'),(25,5,1,1,1,'Shahid','9876543205','s@gmail.com','2026-03-05','16:00:00','Kolhapur Garage','AC not cooling',6200.00,'Completed','Refilled AC gas and cleaned vents.','2026-03-01 09:00:00'),(26,5,2,2,2,'Shahid','9876543205','s@gmail.com','2026-03-08','11:00:00','Kolhapur Garage','Battery dead, needs replacement',8700.00,'In Progress','Waiting for new battery delivery.','2026-03-06 08:00:00'),(27,5,1,1,2,'Shahid','9876543205','s@gmail.com','2026-03-12','10:30:00','Kolhapur Garage','Headlights flickering',3500.00,'Accepted','Scheduled for tomorrow.','2026-03-08 10:00:00'),(28,5,2,2,1,'Shahid','9876543205','s@gmail.com','2026-03-15','13:00:00','Kolhapur Garage','Regular servicing',4500.00,'Pending',NULL,'2026-03-08 11:00:00'),(29,5,1,1,2,'Shahid','9876543205','s@gmail.com','2026-03-20','09:00:00','Kolhapur Garage','Gear box getting stuck',12500.00,'Pending',NULL,'2026-03-08 11:15:00'),(30,5,2,2,1,'Shahid','9876543205','s@gmail.com','2026-03-25','15:00:00','Kolhapur Garage','Wiper blades replacement',1200.00,'Pending',NULL,'2026-03-08 11:30:00'),(31,5,1,1,2,'Shahid','9876543205','s@gmail.com','2026-04-01','10:00:00','Kolhapur Garage','Tyre alignment and balancing',2500.00,'Pending',NULL,'2026-03-08 11:45:00');
/*!40000 ALTER TABLE `appointments` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `parts`
--

DROP TABLE IF EXISTS `parts`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `parts` (
  `id` int NOT NULL AUTO_INCREMENT,
  `service_id` int NOT NULL,
  `part_name` varchar(120) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `price` decimal(10,2) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `service_id` (`service_id`),
  CONSTRAINT `parts_ibfk_1` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `parts`
--

LOCK TABLES `parts` WRITE;
/*!40000 ALTER TABLE `parts` DISABLE KEYS */;
INSERT INTO `parts` VALUES (1,2,'Oil Filter',500.00),(2,2,'Fuel Pump',3500.00),(3,2,'Air Filter',700.00),(4,2,'Gear Box',5000.00),(5,2,'Brake Pad',1200.00),(6,2,'Clutch Plate',4500.00),(7,2,'Radiator Hose',900.00),(8,2,'Battery',6500.00),(9,2,'Alternator',7200.00),(10,2,'Starter Motor',6800.00),(11,2,'Wheel Bearing',1500.00),(12,2,'Suspension Spring',3200.00),(13,2,'Timing Belt',2100.00),(14,2,'Turbo Charger',15000.00);
/*!40000 ALTER TABLE `parts` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `service_pricing`
--

DROP TABLE IF EXISTS `service_pricing`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `service_pricing` (
  `id` int NOT NULL AUTO_INCREMENT,
  `model_id` int NOT NULL,
  `service_id` int NOT NULL,
  `parts_cost` decimal(10,2) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `model_id` (`model_id`),
  KEY `service_id` (`service_id`),
  CONSTRAINT `service_pricing_ibfk_1` FOREIGN KEY (`model_id`) REFERENCES `truck_models` (`id`),
  CONSTRAINT `service_pricing_ibfk_2` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `service_pricing`
--

LOCK TABLES `service_pricing` WRITE;
/*!40000 ALTER TABLE `service_pricing` DISABLE KEYS */;
INSERT INTO `service_pricing` VALUES (1,1,1,1200.00),(2,2,1,1500.00);
/*!40000 ALTER TABLE `service_pricing` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `services`
--

DROP TABLE IF EXISTS `services`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `services` (
  `id` int NOT NULL AUTO_INCREMENT,
  `service_name` varchar(120) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `labor_charge` decimal(10,2) NOT NULL,
  `service_type` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `service_name` (`service_name`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `services`
--

LOCK TABLES `services` WRITE;
/*!40000 ALTER TABLE `services` DISABLE KEYS */;
INSERT INTO `services` VALUES (1,'Periodic Maintenance Service',800.00,'maintenance'),(2,'Repair Parts Service',1500.00,'repair');
/*!40000 ALTER TABLE `services` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `truck_brands`
--

DROP TABLE IF EXISTS `truck_brands`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `truck_brands` (
  `id` int NOT NULL AUTO_INCREMENT,
  `brand_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `brand_name` (`brand_name`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `truck_brands`
--

LOCK TABLES `truck_brands` WRITE;
/*!40000 ALTER TABLE `truck_brands` DISABLE KEYS */;
INSERT INTO `truck_brands` VALUES (2,'Ashok Leyland'),(5,'BharatBenz'),(4,'Eicher'),(7,'Isuzu'),(3,'Mahindra'),(1,'Tata'),(6,'Volvo');
/*!40000 ALTER TABLE `truck_brands` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `truck_models`
--

DROP TABLE IF EXISTS `truck_models`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `truck_models` (
  `id` int NOT NULL AUTO_INCREMENT,
  `brand_id` int NOT NULL,
  `model_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  KEY `brand_id` (`brand_id`),
  CONSTRAINT `truck_models_ibfk_1` FOREIGN KEY (`brand_id`) REFERENCES `truck_brands` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `truck_models`
--

LOCK TABLES `truck_models` WRITE;
/*!40000 ALTER TABLE `truck_models` DISABLE KEYS */;
INSERT INTO `truck_models` VALUES (1,1,'Tata 407'),(2,2,'Ecomet 1212'),(3,1,'Tata 709'),(4,1,'Tata Prima 5530'),(5,2,'Ashok Leyland Dost'),(6,2,'Ashok Leyland 2820'),(7,3,'Mahindra Blazo X 49'),(8,3,'Mahindra Furio 12'),(9,4,'Eicher Pro 3015'),(10,4,'Eicher Pro 6028'),(11,5,'BharatBenz 1217C'),(12,5,'BharatBenz 2823R'),(13,6,'Volvo FMX 460'),(14,6,'Volvo FH 520'),(15,7,'Isuzu NPR'),(16,7,'Isuzu FTR');
/*!40000 ALTER TABLE `truck_models` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(64) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(120) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `password_hash` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `role` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `created_at` datetime NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=25 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'admin','admin@example.com','scrypt:32768:8:1$2PyoMvUIYJr8Yhp7$a60a06ff3d807c97cb7e9218d51b10aa6dac4d8ede1073d91558583c22513542c10df39badffa7e12ede01a71cbdce22f2b5e33b64bb63487173d5e6914154c0','admin',1,'2026-01-05 10:00:00'),(2,'staff','staff@example.com','scrypt:32768:8:1$OxJHK0DDu27GoyjD$ebdcd2ec7f748be42764de3bd4cb62400d07197d4f006942cfe5bcb90c82c16b87580e8013abad8e6f43ac2a90e2f8cb41620a25404a8fe280baf77ee24186f9','staff',1,'2026-01-10 09:15:00'),(3,'owner','owner@example.com','scrypt:32768:8:1$nmo9vvPknQMIYiQ7$5e96749605a606f3c10991de268d6f6534641f00c12c5a6df6a390eda806751af5221eae3c6878fd0f10c11f21a6889c100b93fabb5ccb221c266aa05d80488e','owner',1,'2026-01-15 10:20:00'),(4,'Atharv','atharvdesai6304@gmail.com','scrypt:32768:8:1$HEY35pqWDkvmrIE3$01b7a9054b4d880a1bf0ae0c7798d4627a21f42520052fbd22693f4f5aff37d9a38cd650d63b7aecd5564331bd9186ec010b55e46acf271929eecd9ef7848a84','owner',1,'2026-01-16 14:15:00'),(5,'Shahid','s@gmail.com','scrypt:32768:8:1$LBugm9GZZAwt8JGS$ee7a8e75504dad90424daa543fd4f55cfa997c138c777da6affeebc8e8bfb03025da3b7a265eccedf787b1815256998fe2686140da793b93b7b9009fc9fca20e','owner',1,'2026-01-18 11:30:00'),(6,'Digamber','ds@gmail.com','scrypt:32768:8:1$WaADZAfgc3YxyFfn$3e58cd436d3f8ffa661fe9a7863b2c846b964e502a2be3d37bd044b148a71287b7142a25c04869abb640ace0e30d62c67811812a842b5b84e52e30ad88e515a0','staff',1,'2026-01-25 14:45:00'),(7,'Siddhesh','sk@gmail.com','scrypt:32768:8:1$VI8uuwHLHc6IaNns$fb0056c3347b25cfbf369f9081e579cac8cdc3238d7a54af253546c565395a0995981db696ede723b06be32e38fbb4d09287a19315a6c3c9c63cf3e28110be8d','staff',1,'2026-02-02 10:00:00'),(8,'Aryan','ap@gmail.com','scrypt:32768:8:1$AYvbjZHUjGPBqfsF$31a01e1dd084d4371d270342179503911e9cd4a2f5f8959f8b15a542000751a6365202a3d800e2a621c390fe8c8059f8415c10c087d41b3935ce716bfd0f6d0d','staff',1,'2026-02-14 16:20:00'),(9,'Ajinkya','au@gmail.com','scrypt:32768:8:1$NjL1ZKmC0KfXssC2$fce9fd49b6751eb79e24d2c4fa8232f34be7f6b46146c5eb9648fa285bf130755d19490a00debc249eea3a8aabb099dc4197321500396ab167b3c7bf83e41382','owner',1,'2026-01-19 09:05:00'),(10,'Sarthak','sn@gmail.com','scrypt:32768:8:1$uiHsBONCJa6PKVDT$150c98251a6f35de00185eed0c90f66b9640ec781ccf8c03b2f0c99f7316b0e3960e00f45ea839ef26daf7233e66d3b1ffdf3c8745e253b659c20429010caa10','owner',1,'2026-01-22 16:40:00'),(11,'Prasad','pk@gmail.com','scrypt:32768:8:1$Snzo791IU5yiu5JY$5b7d727baa322aac9b0778956d54d525fedb2412b2f1921cd3b26746a4ff97a859e4a42cf2dc9c84ed4868f5c45c08e2827faaa7acc65d569ed93e1667b5aae2','owner',1,'2026-01-24 11:25:00'),(12,'Sairaj','ssk@gmail.com','scrypt:32768:8:1$n38LmjqwXze8sNuG$dcc89056fbcad497f724d20984e6f3b1815c6b0e6b77549625a07820bea5aa9b3adf808eadb2094c0b73652a95538ca2d858d09f625da8694004764e38698f03','owner',1,'2026-01-28 13:50:00'),(13,'Sahil','sd@gmail.com','scrypt:32768:8:1$jDjOp4GIGfV1jN4h$718dfbc01fe56ce8920073b261ce5ded5ee3d777d74ffd43f7ef5fd213922bccf9a140ea7be3e5c291e7e47cb66b048238a07e7fb665495160147922fc040841','owner',1,'2026-01-31 15:10:00'),(14,'Viraj','vp@gmail.com','scrypt:32768:8:1$Kq0WEZSQg4p79BpO$939ea7a5ffd8d6a8de52867ee129a49a5f50e184a2d32cb11222f28cbc8277dbefec76e6787b9ea508db413084917fb8235f44c1f1798a6583ded579ebbfa772','owner',1,'2026-02-01 08:30:00'),(15,'Shiv','sg@gmail.com','scrypt:32768:8:1$5L0n0OMbw67WK5IL$3b9c48a7915a475a072d2eddfaf936db802462a519b475b70597e5bf5bc2000b2a260f86596fe7d22cbbdd92dc12d9bb4c984598508e089f0bbe3a7114b1571c','owner',1,'2026-02-04 12:45:00'),(16,'Rushi','rr@gmail.com','scrypt:32768:8:1$fObRFWC7FXa0KHMy$f48f2f811f49c20278b528bf2874f38347d6c45606493e8383a82244ed6c714d8b5af3a6b7827a533e626628c7fd35450d542d6da650a004855f79885cf9f56b','owner',1,'2026-02-07 10:15:00'),(17,'Pratik','pc@gmail.com','scrypt:32768:8:1$5a7olCIGsxVigMuq$a8d51c7de1612ec9bd4ee941207470faae16ec61e2f7644bd7233acfa76cd50441c89ca7b850c76cf690dca23bf275f87f4487f86a25982cab77f96910205254','owner',1,'2026-02-10 14:00:00'),(18,'Vinod','vc@gmail.com','scrypt:32768:8:1$kQKRb5JiZQHtV7gS$358e74cad8bee33e4b9d31319407ce84e937c162c2e79cc3dec2f453849e550b6748dc27b1c99f672e8b06d2bb65560c213ee094850702f0237adb884e0f3f91','owner',1,'2026-02-12 09:30:00'),(19,'Ritesh','rp@gmail.com','scrypt:32768:8:1$8AwFMTDRwHAHOhZI$dfd866af326e6c6232ed19ab84749d14f6b76907041188e8183ab6707bb3b41560f845394a363113e72ca9c98ae989a61e61dc8c17e2b1593001520034ad4bc9','owner',1,'2026-02-15 16:50:00'),(20,'Maruti','mt@gmail.com','scrypt:32768:8:1$4mKGtzgThO1JQyQd$268ca10841310fe612ebed95136c9890bddc032592d3a65867bca142d87585d98fb04abf6e11ba05db41a4fac653eb67a55c15f7fa3a9e7f876848fcb4665b2e','owner',1,'2026-02-18 11:10:00'),(21,'Vishu','vb@gmail.com','scrypt:32768:8:1$0n8ICxT91pDIrBV5$6aeec162323b095ff3b5df9946e4071010cad01e6652d52777842c0122f5c5482294d68aeb9724140072cf9f25e34fe93439ec964baef2eac41a569e94a42cf7','owner',1,'2026-02-21 13:20:00'),(22,'Deepak','dl@gmail.com','scrypt:32768:8:1$ZySlW4ca5Hbt8qsu$787e15cd7e7ed5621f6f8cb5ad6f6ccbba378f8fbeaf79056120bf02520cec8cd56a135c9c2fb388e26dbfb207e5347f8a758f634957caaaeb1c8937b20422ee','owner',1,'2026-02-24 15:35:00'),(23,'Vinayak','vd@gmail.com','scrypt:32768:8:1$eF72OVF8EJ3p2hGO$80414cd2d206d259781d2370d08e06c85aa94a382ef4568df1977ed664f3e0142548c01c29e5b18e1dfc844eb63992099f7262a98a8c8e0a9b63bd6e55df4196','owner',1,'2026-03-08 05:48:37'),(24,'Pruthvi','pac@gmail.com','scrypt:32768:8:1$PcvHaVkUmK1nRI3U$d9fb27b46f3ccbf15df0e813f9ff904a58a075f6ec214feeecf7f24b0285c568ce748e8e6c70d8c1e33cf466118fd120ba90b06f2ba6ed5345a13e1d8e096f1b','owner',1,'2026-03-08 05:49:19');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-03-12 11:58:57
