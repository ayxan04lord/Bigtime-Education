-- MySQL dump 10.13  Distrib 8.0.36, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: bigtime_education
-- ------------------------------------------------------
-- Server version	8.4.0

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
-- Table structure for table `about_studenttestimonial`
--

DROP TABLE IF EXISTS `about_studenttestimonial`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `about_studenttestimonial` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `student_name_az` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `student_name_en` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `student_name_ru` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `university_az` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `university_en` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `university_ru` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `review_az` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `review_en` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `review_ru` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `rating` int NOT NULL,
  `image` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `order` int DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `about_studenttestimonial`
--

LOCK TABLES `about_studenttestimonial` WRITE;
/*!40000 ALTER TABLE `about_studenttestimonial` DISABLE KEYS */;
INSERT INTO `about_studenttestimonial` VALUES (1,'Kamran Əliyev','Kamran Aliyev','Камран Алиев','Moskva Dövlət Universiteti','Moscow State University','Московский государственный университет','BIG TIME Education komandası məni hər addımda dəstəklədi. Sənədlərdən tutmuş viza prosessinə qədər hər şey mükəmməl idi. Təşəkkür edirəm!','BIG TIME Education team supported me at every step. Everything from documents to visa process was perfect. Thank you!','Команда BIG TIME Education поддерживала меня на каждом шагу. Все от документов до визового процесса было идеально. Спасибо!',5,'testimonials/kamran.jpg',1,1,'2026-01-21 12:15:19.718048','2026-01-21 12:26:16.634978'),(2,'Aysel Həsənova','Aysel Hasanova','Айсель Гасанова','İstanbul Universiteti','Istanbul University','Стамбульский университет','Türkiyədə təhsil almaq arzum idi və BIG TIME Education bunu gerçəkləşdirdi. Peşəkar yanaşma və səmimi münasibət üçün minnətdaram.','Studying in Turkey was my dream and BIG TIME Education made it come true. I am grateful for the professional approach and sincere attitude.','Учеба в Турции была моей мечтой, и BIG TIME Education воплотила ее в жизнь. Благодарна за профессиональный подход и искреннее отношение.',5,'testimonials/aysel.jpg',1,2,'2026-01-21 12:15:19.722874','2026-01-21 12:26:16.640962'),(3,'Orxan Məmmədov','Orkhan Mammadov','Орхан Мамедов','Berlin Texniki Universiteti','Technical University of Berlin','Берлинский технический университет','Almaniyada Ausbildung proqramına qəbul olmaq üçün BIG TIME Education-dan kömək aldım. İndi uğurla işləyirəm və çox məmnunam.','I got help from BIG TIME Education to get accepted into the Ausbildung program in Germany. Now I work successfully and I am very satisfied.','Я получил помощь от BIG TIME Education для поступления в программу Ausbildung в Германии. Теперь я успешно работаю и очень доволен.',5,'testimonials/orxan.jpg',1,3,'2026-01-21 12:15:19.726586','2026-01-21 12:26:16.647943'),(4,'Günel Rəhimova','Gunel Rahimova','Гюнель Рагимова','Milano Universiteti','University of Milan','Миланский университет','İtaliyada təhsil almaq həmişə arzum idi. BIG TIME Education sayəsində bu arzu gerçək oldu. Çox təşəkkür edirəm!','Studying in Italy has always been my dream. Thanks to BIG TIME Education, this dream came true. Thank you very much!','Учеба в Италии всегда была моей мечтой. Благодаря BIG TIME Education эта мечта стала реальностью. Большое спасибо!',5,'testimonials/gunel.jpg',1,4,'2026-01-21 12:15:19.728691','2026-01-21 12:26:16.653930'),(5,'Tural Qasımov','Tural Gasimov','Турал Касимов','Sankt-Peterburq Universiteti','Saint Petersburg University','Санкт-Петербургский университет','Rusiyada təhsil prosesi çox asan keçdi. BIG TIME Education komandası hər zaman əlaqədə idi və bütün suallarıma cavab verdi.','The education process in Russia went very smoothly. The BIG TIME Education team was always in touch and answered all my questions.','Процесс обучения в России прошел очень легко. Команда BIG TIME Education всегда была на связи и отвечала на все мои вопросы.',5,'testimonials/tural.jpg',1,5,'2026-01-21 12:15:19.730692','2026-01-21 12:26:16.659912'),(6,'Zeynəb Əliyeva','Zeynab Aliyeva','Зейнаб Алиева','Roma Universiteti','University of Rome','Римский университет','BIG TIME Education ilə işləmək çox rahat idi. Bütün proseslər şəffaf və sürətli keçdi. Hər kəsə tövsiyə edirəm!','Working with BIG TIME Education was very comfortable. All processes were transparent and fast. I recommend it to everyone!','Работать с BIG TIME Education было очень комфортно. Все процессы были прозрачными и быстрыми. Рекомендую всем!',5,'testimonials/zeynab.jpg',1,6,'2026-01-21 12:15:19.735678','2026-01-21 12:26:16.664899');
/*!40000 ALTER TABLE `about_studenttestimonial` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `about_successstory`
--

DROP TABLE IF EXISTS `about_successstory`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `about_successstory` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name_az` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name_en` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name_ru` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `university_az` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `university_en` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `university_ru` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `education_years` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `rating` int NOT NULL,
  `image` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `order` int DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `review_az` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `review_en` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `review_ru` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `about_successstory`
--

LOCK TABLES `about_successstory` WRITE;
/*!40000 ALTER TABLE `about_successstory` DISABLE KEYS */;
INSERT INTO `about_successstory` VALUES (1,'Əli Məmmədov','Ali Mammadov','Али Мамедов','Moskva Tibb Universiteti','Moscow Medical University','Московский медицинский университет','2019-2025',5,'success_stories/ali.jpg',1,1,'2026-01-21 12:18:02.145485','2026-01-21 12:26:16.671900','BIG TIME Education sayəsində Moskvada tibb təhsili aldım. İndi Rusiyada uğurla həkimlik edirem.','Thanks to BIG TIME Education, I received medical education in Moscow. Now I am successfully practicing medicine in Russia.','Благодаря BIG TIME Education я получил медицинское образование в Москве. Теперь я успешно практикую медицину в России.'),(2,'Leyla Əliyeva','Leyla Aliyeva','Лейла Алиева','Berlin Texniki Universiteti','Technical University of Berlin','Берлинский технический университет','2020-2023',5,'success_stories/leyla.jpg',1,2,'2026-01-21 12:18:02.148465','2026-01-21 12:26:16.678865','Almaniyada Ausbildung proqramından sonra indi böyük bir şirkətdə mühendis kimi çalışıram.','After the Ausbildung program in Germany, I now work as an engineer in a large company.','После программы Ausbildung в Германии я теперь работаю инженером в крупной компании.'),(3,'Rəşad Qasımov','Rashad Gasimov','Рашад Касимов','İstanbul İqtisad Universiteti','Istanbul Economics University','Стамбульский экономический университет','2018-2022',5,'success_stories/rashad.jpg',1,3,'2026-01-21 12:18:02.152456','2026-01-21 12:26:16.685843','Türkiyədə təhsil aldıqdan sonra beynəlxalq bir bankda analitik kimi işləyirəm.','After studying in Turkey, I work as an analyst in an international bank.','После учебы в Турции я работаю аналитиком в международном банке.'),(4,'Nigar Həsənova','Nigar Hasanova','Нигяр Гасанова','Milano Hüquq Universiteti','Milan Law University','Миланский юридический университет','2017-2021',5,'success_stories/nigar.jpg',1,4,'2026-01-21 12:18:02.154450','2026-01-21 12:26:16.690829','İtaliyada hüquq təhsili aldım və indi Avropada beynəlxalq hüquq sahəsində çalışıram.','I studied law in Italy and now work in international law in Europe.','Я изучала право в Италии и теперь работаю в области международного права в Европе.'),(5,'Elvin Rəhimov','Elvin Rahimov','Эльвин Рагимов','Sankt-Peterburq IT Universiteti','Saint Petersburg IT University','Санкт-Петербургский IT университет','2019-2023',5,'success_stories/elvin.jpg',1,5,'2026-01-21 12:18:02.157444','2026-01-21 12:26:16.695817','Rusiyada proqramlaşdırma təhsili aldım və indi Google-da software developer kimi işləyirəm.','I studied programming in Russia and now work as a software developer at Google.','Я изучал программирование в России и теперь работаю разработчиком программного обеспечения в Google.'),(6,'Səbinə Məmmədova','Sabina Mammadova','Сабина Мамедова','Roma Arxitektura Universiteti','Rome Architecture University','Римский архитектурный университет','2016-2021',5,'success_stories/sabina.jpg',1,6,'2026-01-21 12:18:02.161432','2026-01-21 12:26:16.699806','İtaliyada arxitektura təhsili aldım və indi Avropada tanınmış layihələrdə iştirak edirəm.','I studied architecture in Italy and now participate in famous projects in Europe.','Я изучала архитектуру в Италии и теперь участвую в известных проектах в Европе.');
/*!40000 ALTER TABLE `about_successstory` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_group`
--

DROP TABLE IF EXISTS `auth_group`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_group`
--

LOCK TABLES `auth_group` WRITE;
/*!40000 ALTER TABLE `auth_group` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_group` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_group_permissions`
--

DROP TABLE IF EXISTS `auth_group_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_group_permissions`
--

LOCK TABLES `auth_group_permissions` WRITE;
/*!40000 ALTER TABLE `auth_group_permissions` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_group_permissions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_permission`
--

DROP TABLE IF EXISTS `auth_permission`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=117 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_permission`
--

LOCK TABLES `auth_permission` WRITE;
/*!40000 ALTER TABLE `auth_permission` DISABLE KEYS */;
INSERT INTO `auth_permission` VALUES (1,'Can add log entry',1,'add_logentry'),(2,'Can change log entry',1,'change_logentry'),(3,'Can delete log entry',1,'delete_logentry'),(4,'Can view log entry',1,'view_logentry'),(5,'Can add permission',2,'add_permission'),(6,'Can change permission',2,'change_permission'),(7,'Can delete permission',2,'delete_permission'),(8,'Can view permission',2,'view_permission'),(9,'Can add group',3,'add_group'),(10,'Can change group',3,'change_group'),(11,'Can delete group',3,'delete_group'),(12,'Can view group',3,'view_group'),(13,'Can add user',4,'add_user'),(14,'Can change user',4,'change_user'),(15,'Can delete user',4,'delete_user'),(16,'Can view user',4,'view_user'),(17,'Can add content type',5,'add_contenttype'),(18,'Can change content type',5,'change_contenttype'),(19,'Can delete content type',5,'delete_contenttype'),(20,'Can view content type',5,'view_contenttype'),(21,'Can add session',6,'add_session'),(22,'Can change session',6,'change_session'),(23,'Can delete session',6,'delete_session'),(24,'Can view session',6,'view_session'),(25,'Can add Sayt Parametrləri',7,'add_sitesettings'),(26,'Can change Sayt Parametrləri',7,'change_sitesettings'),(27,'Can delete Sayt Parametrləri',7,'delete_sitesettings'),(28,'Can view Sayt Parametrləri',7,'view_sitesettings'),(29,'Can add Əlaqə Bölməsi',8,'add_contactsection'),(30,'Can change Əlaqə Bölməsi',8,'change_contactsection'),(31,'Can delete Əlaqə Bölməsi',8,'delete_contactsection'),(32,'Can view Əlaqə Bölməsi',8,'view_contactsection'),(33,'Can add Xəbər',9,'add_news'),(34,'Can change Xəbər',9,'change_news'),(35,'Can delete Xəbər',9,'delete_news'),(36,'Can view Xəbər',9,'view_news'),(37,'Can add Yeniliklər Bölməsi',10,'add_newssection'),(38,'Can change Yeniliklər Bölməsi',10,'change_newssection'),(39,'Can delete Yeniliklər Bölməsi',10,'delete_newssection'),(40,'Can view Yeniliklər Bölməsi',10,'view_newssection'),(41,'Can add Ölkə',11,'add_country'),(42,'Can change Ölkə',11,'change_country'),(43,'Can delete Ölkə',11,'delete_country'),(44,'Can view Ölkə',11,'view_country'),(45,'Can add Universitet Növü',12,'add_universitytype'),(46,'Can change Universitet Növü',12,'change_universitytype'),(47,'Can delete Universitet Növü',12,'delete_universitytype'),(48,'Can view Universitet Növü',12,'view_universitytype'),(49,'Can add Universitet',13,'add_university'),(50,'Can change Universitet',13,'change_university'),(51,'Can delete Universitet',13,'delete_university'),(52,'Can view Universitet',13,'view_university'),(53,'Can add Universitet Şəkli',14,'add_universityimage'),(54,'Can change Universitet Şəkli',14,'change_universityimage'),(55,'Can delete Universitet Şəkli',14,'delete_universityimage'),(56,'Can view Universitet Şəkli',14,'view_universityimage'),(57,'Can add Özəl Universitet',15,'add_privateuniversity'),(58,'Can change Özəl Universitet',15,'change_privateuniversity'),(59,'Can delete Özəl Universitet',15,'delete_privateuniversity'),(60,'Can view Özəl Universitet',15,'view_privateuniversity'),(61,'Can add Özəl Universitetlər Bölməsi',16,'add_privateuniversitysection'),(62,'Can change Özəl Universitetlər Bölməsi',16,'change_privateuniversitysection'),(63,'Can delete Özəl Universitetlər Bölməsi',16,'delete_privateuniversitysection'),(64,'Can view Özəl Universitetlər Bölməsi',16,'view_privateuniversitysection'),(65,'Can add Dövlət Universiteti',17,'add_stateuniversity'),(66,'Can change Dövlət Universiteti',17,'change_stateuniversity'),(67,'Can delete Dövlət Universiteti',17,'delete_stateuniversity'),(68,'Can view Dövlət Universiteti',17,'view_stateuniversity'),(69,'Can add Dövlət Universitetləri Bölməsi',18,'add_stateuniversitysection'),(70,'Can change Dövlət Universitetləri Bölməsi',18,'change_stateuniversitysection'),(71,'Can delete Dövlət Universitetləri Bölməsi',18,'delete_stateuniversitysection'),(72,'Can view Dövlət Universitetləri Bölməsi',18,'view_stateuniversitysection'),(73,'Can add Haqqımızda Xüsusiyyəti',19,'add_aboutfeature'),(74,'Can change Haqqımızda Xüsusiyyəti',19,'change_aboutfeature'),(75,'Can delete Haqqımızda Xüsusiyyəti',19,'delete_aboutfeature'),(76,'Can view Haqqımızda Xüsusiyyəti',19,'view_aboutfeature'),(77,'Can add Haqqımızda Bölməsi',20,'add_aboutsection'),(78,'Can change Haqqımızda Bölməsi',20,'change_aboutsection'),(79,'Can delete Haqqımızda Bölməsi',20,'delete_aboutsection'),(80,'Can view Haqqımızda Bölməsi',20,'view_aboutsection'),(81,'Can add Missiya/Vizyon',21,'add_missionvision'),(82,'Can change Missiya/Vizyon',21,'change_missionvision'),(83,'Can delete Missiya/Vizyon',21,'delete_missionvision'),(84,'Can view Missiya/Vizyon',21,'view_missionvision'),(85,'Can add Komanda Üzvü',22,'add_teammember'),(86,'Can change Komanda Üzvü',22,'change_teammember'),(87,'Can delete Komanda Üzvü',22,'delete_teammember'),(88,'Can view Komanda Üzvü',22,'view_teammember'),(89,'Can add Universitet Növü',23,'add_universitytype'),(90,'Can change Universitet Növü',23,'change_universitytype'),(91,'Can delete Universitet Növü',23,'delete_universitytype'),(92,'Can view Universitet Növü',23,'view_universitytype'),(93,'Can add Universitet',24,'add_university'),(94,'Can change Universitet',24,'change_university'),(95,'Can delete Universitet',24,'delete_university'),(96,'Can view Universitet',24,'view_university'),(97,'Can add Uğur Hekayəsi',25,'add_successstory'),(98,'Can change Uğur Hekayəsi',25,'change_successstory'),(99,'Can delete Uğur Hekayəsi',25,'delete_successstory'),(100,'Can view Uğur Hekayəsi',25,'view_successstory'),(101,'Can add Tələbə Rəyi',26,'add_studenttestimonial'),(102,'Can change Tələbə Rəyi',26,'change_studenttestimonial'),(103,'Can delete Tələbə Rəyi',26,'delete_studenttestimonial'),(104,'Can view Tələbə Rəyi',26,'view_studenttestimonial'),(105,'Can add Tez-tez verilən sual',27,'add_faq'),(106,'Can change Tez-tez verilən sual',27,'change_faq'),(107,'Can delete Tez-tez verilən sual',27,'delete_faq'),(108,'Can view Tez-tez verilən sual',27,'view_faq'),(109,'Can add SEO Tənzimləməsi',28,'add_seosettings'),(110,'Can change SEO Tənzimləməsi',28,'change_seosettings'),(111,'Can delete SEO Tənzimləməsi',28,'delete_seosettings'),(112,'Can view SEO Tənzimləməsi',28,'view_seosettings'),(113,'Can add Müraciət',29,'add_application'),(114,'Can change Müraciət',29,'change_application'),(115,'Can delete Müraciət',29,'delete_application'),(116,'Can view Müraciət',29,'view_application');
/*!40000 ALTER TABLE `auth_permission` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_user`
--

DROP TABLE IF EXISTS `auth_user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) COLLATE utf8mb4_unicode_ci NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `first_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `last_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(254) COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_user`
--

LOCK TABLES `auth_user` WRITE;
/*!40000 ALTER TABLE `auth_user` DISABLE KEYS */;
INSERT INTO `auth_user` VALUES (1,'pbkdf2_sha256$1000000$3yAZu2RRslGkDEo7oqpxvd$g84RHh1kHNFma6fePucPdz0hbiyNjhRVmLn462O8DGU=','2026-01-21 08:00:34.979257',1,'admin','','','admin@gmail.com',1,1,'2026-01-12 12:52:08.887609');
/*!40000 ALTER TABLE `auth_user` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_user_groups`
--

DROP TABLE IF EXISTS `auth_user_groups`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_user_groups`
--

LOCK TABLES `auth_user_groups` WRITE;
/*!40000 ALTER TABLE `auth_user_groups` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_user_groups` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_user_user_permissions`
--

DROP TABLE IF EXISTS `auth_user_user_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_user_user_permissions`
--

LOCK TABLES `auth_user_user_permissions` WRITE;
/*!40000 ALTER TABLE `auth_user_user_permissions` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_user_user_permissions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `contact_application`
--

DROP TABLE IF EXISTS `contact_application`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `contact_application` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `full_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `phone` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(254) COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `notes` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `contact_application`
--

LOCK TABLES `contact_application` WRITE;
/*!40000 ALTER TABLE `contact_application` DISABLE KEYS */;
INSERT INTO `contact_application` VALUES (1,'Айхан Мустафаев','+994556772714','ayxan.mustafayev.2004@mail.ru','pending','2026-01-21 08:43:54.001364','2026-01-21 08:43:54.001364',''),(3,'Айхан Мустафаев','+994556772714','ayxan.mustafayev.2004@mail.ru','contacted','2026-01-21 08:47:31.575029','2026-01-21 08:47:47.263686',''),(4,'Айхан Мустафаев','+994556772714','ayxan.mustafayev.2004@mail.ru','pending','2026-01-21 08:57:16.477113','2026-01-21 08:57:16.477113',''),(5,'Ayxan Mustafayev','+994708818700','ayxan.mustafayev.2004@mail.ru','pending','2026-01-21 10:54:49.477346','2026-01-21 10:54:49.477346',''),(6,'Айхан Мустафаев','708818700','ayxan.mustafayev.2004@mail.ru','pending','2026-01-21 13:08:22.989454','2026-01-21 13:08:22.989454','');
/*!40000 ALTER TABLE `contact_application` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `core_seosettings`
--

DROP TABLE IF EXISTS `core_seosettings`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `core_seosettings` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `page` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `title` varchar(60) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `description` longtext COLLATE utf8mb4_unicode_ci,
  `keywords` longtext COLLATE utf8mb4_unicode_ci,
  `og_title` varchar(95) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `og_description` longtext COLLATE utf8mb4_unicode_ci,
  `og_image` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `og_type` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `twitter_card` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `twitter_site` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `twitter_creator` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `robots_txt` longtext COLLATE utf8mb4_unicode_ci,
  `enable_canonical_urls` tinyint(1) NOT NULL,
  `enable_sitemap` tinyint(1) NOT NULL,
  `google_analytics_id` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `google_tag_manager_id` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `google_search_console_verification` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `page` (`page`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `core_seosettings`
--

LOCK TABLES `core_seosettings` WRITE;
/*!40000 ALTER TABLE `core_seosettings` DISABLE KEYS */;
/*!40000 ALTER TABLE `core_seosettings` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `core_sitesettings`
--

DROP TABLE IF EXISTS `core_sitesettings`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `core_sitesettings` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `phone_primary` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `phone_secondary` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email_primary` varchar(254) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email_secondary` varchar(254) COLLATE utf8mb4_unicode_ci NOT NULL,
  `address` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `city` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `country` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `working_hours_weekdays` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `working_hours_weekend` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `facebook_url` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `instagram_url` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `linkedin_url` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `twitter_url` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `youtube_url` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `whatsapp_number` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `map_embed_code` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `site_name` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `site_description` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `logo` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `favicon` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `core_sitesettings`
--

LOCK TABLES `core_sitesettings` WRITE;
/*!40000 ALTER TABLE `core_sitesettings` DISABLE KEYS */;
INSERT INTO `core_sitesettings` VALUES (1,'+994501234567','','test@example.com','','','','','','','','','','','','','','Test Sayt','','','','2026-01-13 10:11:58.916737','2026-01-13 10:11:58.916737');
/*!40000 ALTER TABLE `core_sitesettings` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_admin_log`
--

DROP TABLE IF EXISTS `django_admin_log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext COLLATE utf8mb4_unicode_ci,
  `object_repr` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `action_flag` smallint unsigned NOT NULL,
  `change_message` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  CONSTRAINT `django_admin_log_chk_1` CHECK ((`action_flag` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_admin_log`
--

LOCK TABLES `django_admin_log` WRITE;
/*!40000 ALTER TABLE `django_admin_log` DISABLE KEYS */;
INSERT INTO `django_admin_log` VALUES (1,'2026-01-14 12:28:38.755219','1','Almaniya',1,'[{\"added\": {}}]',11,1),(2,'2026-01-14 12:46:04.646411','1','Münik universiteti (Almaniya)',1,'[{\"added\": {}}]',13,1),(3,'2026-01-14 13:05:20.962544','3','Xəzər Universiteti',2,'[{\"changed\": {\"fields\": [\"S\\u0131ralama\"]}}]',24,1),(4,'2026-01-14 13:05:20.963541','4','ADA Universiteti',2,'[{\"changed\": {\"fields\": [\"S\\u0131ralama\"]}}]',24,1),(5,'2026-01-21 08:47:47.264683','3','Айхан Мустафаев - +994556772714',2,'[{\"changed\": {\"fields\": [\"Status\"]}}]',29,1);
/*!40000 ALTER TABLE `django_admin_log` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_content_type`
--

DROP TABLE IF EXISTS `django_content_type`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `model` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=30 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_content_type`
--

LOCK TABLES `django_content_type` WRITE;
/*!40000 ALTER TABLE `django_content_type` DISABLE KEYS */;
INSERT INTO `django_content_type` VALUES (26,'about','studenttestimonial'),(25,'about','successstory'),(1,'admin','logentry'),(3,'auth','group'),(2,'auth','permission'),(4,'auth','user'),(29,'contact','application'),(8,'contact','contactsection'),(5,'contenttypes','contenttype'),(28,'core','seosettings'),(7,'core','sitesettings'),(19,'home','aboutfeature'),(20,'home','aboutsection'),(27,'home','faq'),(21,'home','missionvision'),(22,'home','teammember'),(11,'international_education','country'),(13,'international_education','university'),(14,'international_education','universityimage'),(12,'international_education','universitytype'),(6,'sessions','session'),(9,'study_aze','news'),(10,'study_aze','newssection'),(15,'study_aze','privateuniversity'),(16,'study_aze','privateuniversitysection'),(17,'study_aze','stateuniversity'),(18,'study_aze','stateuniversitysection'),(24,'study_aze','university'),(23,'study_aze','universitytype');
/*!40000 ALTER TABLE `django_content_type` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=59 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_migrations`
--

LOCK TABLES `django_migrations` WRITE;
/*!40000 ALTER TABLE `django_migrations` DISABLE KEYS */;
INSERT INTO `django_migrations` VALUES (1,'contenttypes','0001_initial','2026-01-12 12:51:34.498634'),(2,'auth','0001_initial','2026-01-12 12:51:35.070404'),(3,'admin','0001_initial','2026-01-12 12:51:35.403173'),(4,'admin','0002_logentry_remove_auto_add','2026-01-12 12:51:35.410158'),(5,'admin','0003_logentry_add_action_flag_choices','2026-01-12 12:51:35.418107'),(6,'contenttypes','0002_remove_content_type_name','2026-01-12 12:51:35.502139'),(7,'auth','0002_alter_permission_name_max_length','2026-01-12 12:51:35.564723'),(8,'auth','0003_alter_user_email_max_length','2026-01-12 12:51:35.588688'),(9,'auth','0004_alter_user_username_opts','2026-01-12 12:51:35.597072'),(10,'auth','0005_alter_user_last_login_null','2026-01-12 12:51:35.650702'),(11,'auth','0006_require_contenttypes_0002','2026-01-12 12:51:35.654499'),(12,'auth','0007_alter_validators_add_error_messages','2026-01-12 12:51:35.663505'),(13,'auth','0008_alter_user_username_max_length','2026-01-12 12:51:35.723296'),(14,'auth','0009_alter_user_last_name_max_length','2026-01-12 12:51:35.781364'),(15,'auth','0010_alter_group_name_max_length','2026-01-12 12:51:35.801329'),(16,'auth','0011_update_proxy_permissions','2026-01-12 12:51:35.809307'),(17,'auth','0012_alter_user_first_name_max_length','2026-01-12 12:51:35.874473'),(18,'contact','0001_initial','2026-01-12 12:51:35.922232'),(19,'contact','0002_delete_sitesettings','2026-01-12 12:51:35.937396'),(20,'contact','0003_alter_contactsection_description_and_more','2026-01-12 12:51:35.942153'),(21,'core','0001_initial','2026-01-12 12:51:35.966313'),(22,'core','0002_remove_sitesettings_map_latitude_and_more','2026-01-12 12:51:36.002462'),(23,'international_education','0001_initial','2026-01-12 12:51:36.296432'),(24,'sessions','0001_initial','2026-01-12 12:51:36.332088'),(25,'study_aze','0001_initial','2026-01-12 12:51:36.378715'),(26,'study_aze','0002_alter_news_author_alter_news_content_and_more','2026-01-12 12:51:36.431649'),(27,'study_aze','0003_alter_news_slug','2026-01-12 12:51:36.500528'),(28,'study_aze','0004_privateuniversity_privateuniversitysection_and_more','2026-01-12 13:30:12.525566'),(29,'home','0001_initial','2026-01-13 07:55:57.907108'),(30,'study_aze','0005_universitytype_university','2026-01-13 13:24:35.025132'),(31,'study_aze','0006_remove_university_address_az_and_more','2026-01-13 13:45:21.240488'),(32,'study_aze','0007_delete_newssection_delete_privateuniversity_and_more','2026-01-14 11:01:17.022698'),(33,'international_education','0002_alter_country_options_alter_university_options_and_more','2026-01-14 11:25:07.071913'),(34,'international_education','0003_remove_university_admission_requirements_az_and_more','2026-01-14 11:32:10.394574'),(35,'international_education','0004_remove_university_accreditation_az_and_more','2026-01-14 11:48:36.373714'),(36,'international_education','0005_remove_country_slug_alter_university_unique_together_and_more','2026-01-14 12:10:58.032437'),(37,'international_education','0006_remove_country_slug_alter_university_unique_together_and_more','2026-01-14 12:20:51.096387'),(38,'international_education','0007_remove_universityimage_description_az_and_more','2026-01-14 12:26:22.833874'),(39,'international_education','0008_alter_university_unique_together_and_more','2026-01-14 12:32:19.804927'),(40,'international_education','0008_fix_slug_fields','2026-01-14 12:33:47.959000'),(41,'international_education','0009_alter_university_unique_together_and_more','2026-01-14 12:38:31.299847'),(42,'international_education','0010_alter_country_slug_az_alter_country_slug_en_and_more','2026-01-14 12:42:38.340198'),(43,'study_aze','0008_alter_news_options_remove_news_content_and_more','2026-01-14 12:58:45.569590'),(44,'study_aze','0009_remove_news_author_news_author_az_news_author_en_and_more','2026-01-14 13:01:22.653724'),(45,'about','0001_initial','2026-01-14 13:29:57.616199'),(46,'about','0002_studenttestimonial','2026-01-14 13:37:10.491907'),(47,'about','0003_successstory_review_az_successstory_review_en_and_more','2026-01-14 13:39:19.533427'),(48,'home','0002_faq_delete_aboutfeature_delete_aboutsection_and_more','2026-01-14 13:42:16.330471'),(49,'about','0004_alter_studenttestimonial_order_and_more','2026-01-14 13:46:00.941154'),(50,'contact','0004_delete_contactsection','2026-01-14 13:46:00.960077'),(51,'home','0003_alter_faq_order','2026-01-14 13:46:00.965064'),(52,'international_education','0011_alter_universityimage_order','2026-01-14 13:46:00.972045'),(53,'study_aze','0010_alter_university_order','2026-01-14 13:46:01.030887'),(54,'core','0003_seosettings','2026-01-15 08:50:36.257535'),(55,'international_education','0012_university_brochure','2026-01-15 11:24:36.846246'),(56,'international_education','0013_remove_university_brochure','2026-01-15 11:28:04.889059'),(57,'contact','0005_initial','2026-01-21 08:39:12.217348'),(58,'core','0004_alter_sitesettings_twitter_url','2026-01-21 12:12:02.433524');
/*!40000 ALTER TABLE `django_migrations` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_session`
--

DROP TABLE IF EXISTS `django_session`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_session` (
  `session_key` varchar(40) COLLATE utf8mb4_unicode_ci NOT NULL,
  `session_data` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_session`
--

LOCK TABLES `django_session` WRITE;
/*!40000 ALTER TABLE `django_session` DISABLE KEYS */;
INSERT INTO `django_session` VALUES ('0zajso9mukazdc0j97ns3d0433kvv6cb','.eJxVjLEOgzAQQ_8lcxWRQMhdx-58A7pLLg1tFSQCU9V_L0gM7Wb72X6rkbY1j1uVZZyiuiqjLr8ZU3hKOUB8ULnPOsxlXSbWR0WftOphjvK6nd2_g0w172smtqkT68E2SAmh66k1aBPDLtG3hJ0JEtEFZO97YEgOrEPZbWxEfb7bbjem:1vgI8Z:urttmYlbuZC8cjmxMCdBlq-kY2y36J4d3-FRzZ8MWag','2026-01-29 07:51:23.354985'),('27y5riot2l8p0iih9xqrv5wp3jnf7omh','.eJxVjLEOgzAQQ_8lcxWRQMhdx-58A7pLLg1tFSQCU9V_L0gM7Wb72X6rkbY1j1uVZZyiuiqjLr8ZU3hKOUB8ULnPOsxlXSbWR0WftOphjvK6nd2_g0w172smtqkT68E2SAmh66k1aBPDLtG3hJ0JEtEFZO97YEgOrEPZbWxEfb7bbjem:1viT8k:Gsyju1Nf_abycn_iKfZFDOeFr_I5t6244SHb_i-0D4U','2026-02-04 08:00:34.983213'),('5wnr5i13m8wgqu9d56p4qkbpmpau5sfq','.eJxVjL0OwyAQg9-FuUIJ-YHL2L3PgO7gSNJGQQIyVX33EilDu9n-bL-FxaMs9sic7OrFJFpx-80I3Yv3E_gn7nOULu4lrSTPirxolo_oebtf3b-DBfNS14SkQs9KG9UABjD9iF0LKpCpEnSH0LeOPQwOSOvRkAmDUQNwtb7helriPG9s8-qZMImppIM_X_wxP8s:1vfZBQ:EWAeRrhpLZDA3t4XvxU5hDhqlttH1UPEwGpmPWR_gdw','2026-01-27 07:51:20.758968'),('lisjzte4llr61uvgz4ciok9z4zj795yd','.eJxVjLEOgzAQQ_8lcxWRQMhdx-58A7pLLg1tFSQCU9V_L0gM7Wb72X6rkbY1j1uVZZyiuiqjLr8ZU3hKOUB8ULnPOsxlXSbWR0WftOphjvK6nd2_g0w172smtqkT68E2SAmh66k1aBPDLtG3hJ0JEtEFZO97YEgOrEPZbWxEfb7bbjem:1vfZW0:tOuFNUCbeBcv6FACpK8XxcoP_XXAMsZknIaeqpFZ0n8','2026-01-27 08:12:36.377594'),('lwogvr5lfaa8mj5pp35s5bnajpvdxtbz','.eJxVjLEOgzAQQ_8lcxWRQMhdx-58A7pLLg1tFSQCU9V_L0gM7Wb72X6rkbY1j1uVZZyiuiqjLr8ZU3hKOUB8ULnPOsxlXSbWR0WftOphjvK6nd2_g0w172smtqkT68E2SAmh66k1aBPDLtG3hJ0JEtEFZO97YEgOrEPZbWxEfb7bbjem:1vfbcp:mBQv8X5y1Pwz0yp8cdmyjDXIRnGbhbZYZJXFUg7P_io','2026-01-27 10:27:47.446672'),('modd8ncp85seuisx06p3ozuikl9zlzl0','.eJxVjLEOgzAQQ_8lcxWRQMhdx-58A7pLLg1tFSQCU9V_L0gM7Wb72X6rkbY1j1uVZZyiuiqjLr8ZU3hKOUB8ULnPOsxlXSbWR0WftOphjvK6nd2_g0w172smtqkT68E2SAmh66k1aBPDLtG3hJ0JEtEFZO97YEgOrEPZbWxEfb7bbjem:1vfZv4:yYo5BZnFu0caY_ZgydNy8q8Ko-Hj0DGG-nKRkU1WNbA','2026-01-27 08:38:30.775138'),('qxenl180tsyfp58slipmzf7h8gmlsnic','.eJxVjLEOgzAQQ_8lcxWRQMhdx-58A7pLLg1tFSQCU9V_L0gM7Wb72X6rkbY1j1uVZZyiuiqjLr8ZU3hKOUB8ULnPOsxlXSbWR0WftOphjvK6nd2_g0w172smtqkT68E2SAmh66k1aBPDLtG3hJ0JEtEFZO97YEgOrEPZbWxEfb7bbjem:1vfat6:HgyocanlwlfRwMyuR3dxYeSlY1GoZRhZXpEHNHhWVuA','2026-01-27 09:40:32.832760'),('rq29fz83c2s6kkocs9q3ihsvs02emc6i','.eJxVjLEOgzAQQ_8lcxWRQMhdx-58A7pLLg1tFSQCU9V_L0gM7Wb72X6rkbY1j1uVZZyiuiqjLr8ZU3hKOUB8ULnPOsxlXSbWR0WftOphjvK6nd2_g0w172smtqkT68E2SAmh66k1aBPDLtG3hJ0JEtEFZO97YEgOrEPZbWxEfb7bbjem:1vfHPY:K4t6KwTEB9w8JXUj4avJRYi4eXQj35pFb9z6S79an-c','2026-01-26 12:52:44.213383'),('uigcmlm97a4utw6xe2xovex4pwenfr2g','.eJxVjLEOgzAQQ_8lcxWRQMhdx-58A7pLLg1tFSQCU9V_L0gM7Wb72X6rkbY1j1uVZZyiuiqjLr8ZU3hKOUB8ULnPOsxlXSbWR0WftOphjvK6nd2_g0w172smtqkT68E2SAmh66k1aBPDLtG3hJ0JEtEFZO97YEgOrEPZbWxEfb7bbjem:1vfadh:y7K3M-KylTxAyqxjUM8oa6ZqJbxdelw2nYL4kY_kQOs','2026-01-27 09:24:37.092284'),('wn29rg1wqbcf4r6ha5lcj46kjjd5fpgu','.eJxVjLEOgzAQQ_8lcxWRQMhdx-58A7pLLg1tFSQCU9V_L0gM7Wb72X6rkbY1j1uVZZyiuiqjLr8ZU3hKOUB8ULnPOsxlXSbWR0WftOphjvK6nd2_g0w172smtqkT68E2SAmh66k1aBPDLtG3hJ0JEtEFZO97YEgOrEPZbWxEfb7bbjem:1vfaXe:1Y8B1FC_1ipbgFnhtQExAtM6gH9KangR5rsaH-iKgi4','2026-01-27 09:18:22.323833');
/*!40000 ALTER TABLE `django_session` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `home_faq`
--

DROP TABLE IF EXISTS `home_faq`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `home_faq` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `question_az` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `question_en` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `question_ru` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `answer_az` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `answer_en` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `answer_ru` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `order` int DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `home_faq`
--

LOCK TABLES `home_faq` WRITE;
/*!40000 ALTER TABLE `home_faq` DISABLE KEYS */;
INSERT INTO `home_faq` VALUES (1,'Qəbul şərtləri nələrdir?','What are the admission requirements?','Каковы условия поступления?','Rusiya universitetlərinə qəbul üçün orta məktəb attestatı və ya bakalavr diplomu tələb olunur. Bəzi ixtisaslar üçün giriş imtahanı və ya rus dili bilgisi sertifikatı lazım ola bilər. Biz sizə bütün sənədlərin hazırlanmasında kömək edirik.','For admission to Russian universities, a high school certificate or bachelor\'s degree is required. Some specialties may require entrance exams or Russian language proficiency certificates. We help you prepare all documents.','Для поступления в российские университеты требуется аттестат о среднем образовании или диплом бакалавра. Для некоторых специальностей могут потребоваться вступительные экзамены или сертификат знания русского языка. Мы поможем вам подготовить все документы.',1,1,'2026-01-21 12:28:50.877825','2026-01-21 12:28:50.878822'),(2,'Təhsil haqqı nə qədərdir?','How much is the tuition fee?','Сколько стоит обучение?','Təhsil haqqı universitet və ixtisasdan asılı olaraq dəyişir. Orta hesabla illik təhsil haqqı $2000-$5000 arasındadır. Biz sizə ən münasib variantları təqdim edirik və ödəniş planları barədə məlumat veririk.','Tuition fees vary depending on the university and specialty. On average, annual tuition fees range from $2000-$5000. We offer you the most suitable options and provide information about payment plans.','Стоимость обучения варьируется в зависимости от университета и специальности. В среднем годовая плата за обучение составляет $2000-$5000. Мы предлагаем вам наиболее подходящие варианты и предоставляем информацию о планах оплаты.',1,2,'2026-01-21 12:28:50.881814','2026-01-21 12:28:50.881814'),(3,'Rus dilini bilməyən tələbələr üçün imkan varmı?','Are there opportunities for students who don\'t know Russian?','Есть ли возможности для студентов, не знающих русский язык?','Bəli! Rus dilini bilməyən tələbələr üçün hazırlıq fakültəsi mövcuddur. 1 il ərzində rus dili və ümumi fənlər öyrədilir. Bundan sonra əsas ixtisas üzrə təhsilə başlaya bilərsiniz.','Yes! There is a preparatory faculty for students who don\'t know Russian. Russian language and general subjects are taught for 1 year. After that, you can start studying your main specialty.','Да! Для студентов, не знающих русский язык, существует подготовительный факультет. В течение 1 года изучаются русский язык и общие предметы. После этого можно начать обучение по основной специальности.',1,3,'2026-01-21 12:28:50.885803','2026-01-21 12:28:50.885803'),(4,'Yaşayış şəraiti necədir?','What are the living conditions?','Каковы условия проживания?','Tələbələr üçün universitet yataqxanaları və ya şəxsi mənzillər mövcuddur. Yataqxana haqqı ayda $50-$150 arasındadır. Biz yerləşmə məsələlərində sizə tam dəstək göstəririk.','University dormitories or private apartments are available for students. Dormitory fees range from $50-$150 per month. We provide full support in accommodation matters.','Для студентов доступны университетские общежития или частные квартиры. Плата за общежитие составляет $50-$150 в месяц. Мы оказываем полную поддержку в вопросах размещения.',1,4,'2026-01-21 12:28:50.888795','2026-01-21 12:28:50.888795'),(5,'Diplomlar Azərbaycanda tanınırmı?','Are diplomas recognized in Azerbaijan?','Признаются ли дипломы в Азербайджане?','Bəli! Rusiya universitetlərinin diplomları Azərbaycanda və bir çox beynəlxalq ölkələrdə tanınır. Biz yalnız akkreditasiyalı və tanınan universitetlərlə işləyirik.','Yes! Diplomas from Russian universities are recognized in Azerbaijan and many international countries. We only work with accredited and recognized universities.','Да! Дипломы российских университетов признаются в Азербайджане и многих международных странах. Мы работаем только с аккредитованными и признанными университетами.',1,5,'2026-01-21 12:28:50.890791','2026-01-21 12:28:50.891787'),(6,'Qəbul prosesi nə qədər vaxt aparır?','How long does the admission process take?','Сколько времени занимает процесс поступления?','Qəbul prosesi adətən 2-4 həftə çəkir. Sənədlərin hazırlanması, təqdimi və qəbul məktubunun alınması bu müddətə daxildir. Biz prosesi sürətləndirmək üçün əlimizdən gələni edirik.','The admission process usually takes 2-4 weeks. This includes document preparation, submission, and receiving the acceptance letter. We do our best to speed up the process.','Процесс поступления обычно занимает 2-4 недели. Это включает подготовку документов, подачу и получение письма о зачислении. Мы делаем все возможное, чтобы ускорить процесс.',1,6,'2026-01-21 12:28:50.894780','2026-01-21 12:28:50.894780');
/*!40000 ALTER TABLE `home_faq` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `international_education_country`
--

DROP TABLE IF EXISTS `international_education_country`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `international_education_country` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name_en` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `flag_emoji` varchar(10) COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `description_az` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `description_en` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `description_ru` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `name_az` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name_ru` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `title_az` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `title_en` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `title_ru` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_description_az` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_description_en` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_description_ru` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_title_az` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_title_en` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_title_ru` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `slug_az` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `slug_en` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `slug_ru` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  KEY `international_education_country_slug_en_95f694ec` (`slug_en`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `international_education_country`
--

LOCK TABLES `international_education_country` WRITE;
/*!40000 ALTER TABLE `international_education_country` DISABLE KEYS */;
INSERT INTO `international_education_country` VALUES (1,'Germany','de',1,'2026-01-14 12:28:38.754223','2026-01-14 12:28:38.754223','<p>AAAAAAAAAAAA</p>','','','Almaniya','Германия','Almaniyada təhsil','','','','','','','','','almaniya','germany','germaniya');
/*!40000 ALTER TABLE `international_education_country` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `international_education_university`
--

DROP TABLE IF EXISTS `international_education_university`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `international_education_university` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name_en` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `founded_year` int DEFAULT NULL,
  `student_count` int DEFAULT NULL,
  `official_website` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `logo` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `qs_ranking` int DEFAULT NULL,
  `times_ranking` int DEFAULT NULL,
  `tuition_fee_min` decimal(10,2) DEFAULT NULL,
  `tuition_fee_max` decimal(10,2) DEFAULT NULL,
  `currency` varchar(10) COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `is_featured` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `country_id` bigint NOT NULL,
  `university_type_id` bigint NOT NULL,
  `city_az` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `city_en` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `city_ru` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description_az` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `description_en` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `description_ru` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `name_az` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name_ru` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_az` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_en` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_ru` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_description_az` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_description_en` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_description_ru` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_title_az` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_title_en` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_title_ru` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `slug_az` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `slug_en` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `slug_ru` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  KEY `international_educat_university_type_id_506e4c50_fk_internati` (`university_type_id`),
  KEY `international_education_university_country_id_a55c5161` (`country_id`),
  CONSTRAINT `international_educat_country_id_a55c5161_fk_internati` FOREIGN KEY (`country_id`) REFERENCES `international_education_country` (`id`),
  CONSTRAINT `international_educat_university_type_id_506e4c50_fk_internati` FOREIGN KEY (`university_type_id`) REFERENCES `international_education_universitytype` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `international_education_university`
--

LOCK TABLES `international_education_university` WRITE;
/*!40000 ALTER TABLE `international_education_university` DISABLE KEYS */;
INSERT INTO `international_education_university` VALUES (1,'munik',2000,67,'','',90,56,1000.00,5000.00,'USD',1,1,'2026-01-14 12:46:04.643420','2026-01-14 12:46:04.644416',1,1,'Münik','','','','','','Münik universiteti','муник','','','','','','','','','','munik-universiteti','munik','munik');
/*!40000 ALTER TABLE `international_education_university` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `international_education_universityimage`
--

DROP TABLE IF EXISTS `international_education_universityimage`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `international_education_universityimage` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `image` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_main` tinyint(1) NOT NULL,
  `order` int NOT NULL,
  `university_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `international_educat_university_id_fefd4e10_fk_internati` (`university_id`),
  CONSTRAINT `international_educat_university_id_fefd4e10_fk_internati` FOREIGN KEY (`university_id`) REFERENCES `international_education_university` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `international_education_universityimage`
--

LOCK TABLES `international_education_universityimage` WRITE;
/*!40000 ALTER TABLE `international_education_universityimage` DISABLE KEYS */;
/*!40000 ALTER TABLE `international_education_universityimage` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `international_education_universitytype`
--

DROP TABLE IF EXISTS `international_education_universitytype`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `international_education_universitytype` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `international_education_universitytype_name_2f9216d8_uniq` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `international_education_universitytype`
--

LOCK TABLES `international_education_universitytype` WRITE;
/*!40000 ALTER TABLE `international_education_universitytype` DISABLE KEYS */;
INSERT INTO `international_education_universitytype` VALUES (2,'private'),(1,'state');
/*!40000 ALTER TABLE `international_education_universitytype` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `study_aze_news`
--

DROP TABLE IF EXISTS `study_aze_news`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `study_aze_news` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `image` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `published_date` date DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `is_published` tinyint(1) NOT NULL,
  `is_featured` tinyint(1) NOT NULL,
  `meta_keywords` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `view_count` int unsigned NOT NULL,
  `content_az` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_en` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_ru` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `description_az` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `description_en` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `description_ru` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_description_az` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_description_en` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_description_ru` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_title_az` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_title_en` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `meta_title_ru` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `published_time` time(6) DEFAULT NULL,
  `slug_az` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `slug_en` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `slug_ru` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `title_az` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `title_en` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `title_ru` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `author_az` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `author_en` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `author_ru` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  KEY `study_aze_news_slug_az_6931aada` (`slug_az`),
  KEY `study_aze_news_slug_en_38f2f71c` (`slug_en`),
  KEY `study_aze_news_slug_ru_2d5bae57` (`slug_ru`),
  CONSTRAINT `study_aze_news_chk_1` CHECK ((`view_count` >= 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `study_aze_news`
--

LOCK TABLES `study_aze_news` WRITE;
/*!40000 ALTER TABLE `study_aze_news` DISABLE KEYS */;
/*!40000 ALTER TABLE `study_aze_news` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `study_aze_university`
--

DROP TABLE IF EXISTS `study_aze_university`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `study_aze_university` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name_az` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name_en` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name_ru` varchar(300) COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `order` int unsigned DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `university_type_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `study_aze_university_university_type_id_3f516ad5_fk_study_aze` (`university_type_id`),
  CONSTRAINT `study_aze_university_university_type_id_3f516ad5_fk_study_aze` FOREIGN KEY (`university_type_id`) REFERENCES `study_aze_universitytype` (`id`),
  CONSTRAINT `study_aze_university_chk_2` CHECK ((`order` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `study_aze_university`
--

LOCK TABLES `study_aze_university` WRITE;
/*!40000 ALTER TABLE `study_aze_university` DISABLE KEYS */;
INSERT INTO `study_aze_university` VALUES (5,'Bakı Dövlət Universiteti','Baku State University','Бакинский государственный университет',1,1,'2026-01-21 12:33:16.368686','2026-01-21 12:33:16.368686',3),(6,'Azərbaycan Texniki Universiteti','Azerbaijan Technical University','Азербайджанский технический университет',1,2,'2026-01-21 12:33:16.374673','2026-01-21 12:33:16.374673',3),(7,'Azərbaycan Tibb Universiteti','Azerbaijan Medical University','Азербайджанский медицинский университет',1,3,'2026-01-21 12:33:16.377662','2026-01-21 12:33:16.377662',3),(8,'Azərbaycan Dövlət İqtisad Universiteti','Azerbaijan State University of Economics','Азербайджанский государственный экономический университет',1,4,'2026-01-21 12:33:16.380655','2026-01-21 12:33:16.381652',3),(9,'Azərbaycan Dillər Universiteti','Azerbaijan University of Languages','Азербайджанский университет языков',1,5,'2026-01-21 12:33:16.384645','2026-01-21 12:33:16.384645',3),(10,'Azərbaycan Memarlıq və İnşaat Universiteti','Azerbaijan University of Architecture and Construction','Азербайджанский архитектурно-строительный университет',1,6,'2026-01-21 12:33:16.386671','2026-01-21 12:33:16.386671',3),(11,'ADA Universiteti','ADA University','Университет АДА',1,1,'2026-01-21 12:33:16.389630','2026-01-21 12:33:16.389630',4),(12,'Xəzər Universiteti','Khazar University','Хазарский университет',1,2,'2026-01-21 12:33:16.392622','2026-01-21 12:33:16.392622',4),(13,'Qafqaz Universiteti','Caucasus University','Кавказский университет',1,3,'2026-01-21 12:33:16.395615','2026-01-21 12:33:16.395615',4),(14,'Bakı Mühəndislik Universiteti','Baku Engineering University','Бакинский инженерный университет',1,4,'2026-01-21 12:33:16.398607','2026-01-21 12:33:16.398607',4),(15,'Bakı Biznes Universiteti','Baku Business University','Бакинский бизнес университет',1,5,'2026-01-21 12:33:16.401598','2026-01-21 12:33:16.401598',4),(16,'Bakı Avrasiya Universiteti','Baku Eurasia University','Бакинский евразийский университет',1,6,'2026-01-21 12:33:16.404591','2026-01-21 12:33:16.404591',4);
/*!40000 ALTER TABLE `study_aze_university` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `study_aze_universitytype`
--

DROP TABLE IF EXISTS `study_aze_universitytype`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `study_aze_universitytype` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `type` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `type` (`type`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `study_aze_universitytype`
--

LOCK TABLES `study_aze_universitytype` WRITE;
/*!40000 ALTER TABLE `study_aze_universitytype` DISABLE KEYS */;
INSERT INTO `study_aze_universitytype` VALUES (3,'government',1,'2026-01-21 12:33:16.361705','2026-01-21 12:33:16.361705'),(4,'private',1,'2026-01-21 12:33:16.364697','2026-01-21 12:33:16.364697');
/*!40000 ALTER TABLE `study_aze_universitytype` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-01-22 11:42:45
