-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: localhost:8889
-- Generation Time: Jan 20, 2026 at 01:23 AM
-- Server version: 8.0.40
-- PHP Version: 8.3.14

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `guesstheword`
--

DELIMITER $$
--
-- Functions
--
CREATE DEFINER=`root`@`localhost` FUNCTION `get_no_of_games_played` (`username` VARCHAR(30)) RETURNS INT DETERMINISTIC BEGIN
	DECLARE game_count INT;
    SELECT COUNT(*) INTO game_count
    FROM gameplayers gp WHERE gp.player = username;
    RETURN game_count;
END$$

CREATE DEFINER=`root`@`localhost` FUNCTION `get_no_of_wins` (`username` VARCHAR(30)) RETURNS INT DETERMINISTIC BEGIN
    DECLARE win_count INT;

    SELECT COUNT(*) INTO win_count
    FROM gameplayers gp
    WHERE gp.player = username AND gp.is_winner = 1;

    RETURN win_count;
END$$

DELIMITER ;

-- --------------------------------------------------------

--
-- Table structure for table `auth`
--

CREATE TABLE `auth` (
  `username` varchar(30) NOT NULL,
  `hashed_pw` varchar(60) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `auth`
--

INSERT INTO `auth` (`username`, `hashed_pw`) VALUES
('gorgeousz', '$2a$10$oBQus69TRDavDxVxXL7thuAnsqd4XoR5qMKvpxkBhoECkzN3kWVUe'),
('jaredz', '$2a$10$RkghGakhj1PqJ8tsOxxJau1smqyrXJ7FUdvH5ePYxqXQh5pi2eS4G'),
('kiel', '$2a$10$/e7l.vT40SNcdZ5IBWxF3.4jkyBWgI8KgFx0PTYf4zP0SDjjyj6t6'),
('quicksilv3r', '$2a$10$xM5puYA0RTLagS3m.ln1XOdEh00wnhNrz3/rjnCw5HEeaJvqzYC.u'),
('roxiee', '$2a$10$REU8xYuUmY2uDx29bzM8L.5147QjuD99QdpKUr65JGhOef7jyagDG'),
('sh4necap', '$2a$10$b3tENC0TZhht46pem7KBjurOyLX8i5TxsMAJFnuk3hPwreRDu1iwS'),
('silent', '$2a$10$X8u4Pv2NLLDLEGThIOG2ZOUhzMBo2kh3YyhfNRjeODMBbMcbfdWlC'),
('zefa', '$2a$10$EW2NlcgCyZCQjqG9TX0Ea.9ItwOgY4sgien69HIkedTAAr80qPKeW');

-- --------------------------------------------------------

--
-- Table structure for table `gameplayers`
--

CREATE TABLE `gameplayers` (
  `game` varchar(36) NOT NULL,
  `player` varchar(30) NOT NULL,
  `is_winner` tinyint(1) NOT NULL DEFAULT '0'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `gameplayers`
--

INSERT INTO `gameplayers` (`game`, `player`, `is_winner`) VALUES
('bc0d153e-4778-452d-be6a-0d10c8368671', 'gorgeousz', 1),
('bc0d153e-4778-452d-be6a-0d10c8368671', 'jaredz', 0),
('bc0d153e-4778-452d-be6a-0d10c8368671', 'kiel', 0),
('bc0d153e-4778-452d-be6a-0d10c8368671', 'quicksilv3r', 0),
('bc0d153e-4778-452d-be6a-0d10c8368671', 'roxiee', 0),
('bc0d153e-4778-452d-be6a-0d10c8368671', 'sh4necap', 0),
('bc0d153e-4778-452d-be6a-0d10c8368671', 'silent', 0),
('c7adc7ce-d046-4e0b-a8e7-b2bdb7d0900d', 'jaredz', 0),
('c7adc7ce-d046-4e0b-a8e7-b2bdb7d0900d', 'quicksilv3r', 1),
('c7adc7ce-d046-4e0b-a8e7-b2bdb7d0900d', 'zefa', 0),
('d25bcd0b-dd27-43ad-8dbe-43760aafe29c', 'quicksilv3r', 1),
('fb984619-cc45-465a-94b7-a32a9f07201e', 'zefa', 1);

-- --------------------------------------------------------

--
-- Table structure for table `games`
--

CREATE TABLE `games` (
  `id` varchar(36) NOT NULL,
  `no_of_players` int NOT NULL,
  `no_of_rounds` int DEFAULT NULL,
  `start_time` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `end_time` timestamp NULL DEFAULT NULL,
  `winner` varchar(30) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `games`
--

INSERT INTO `games` (`id`, `no_of_players`, `no_of_rounds`, `start_time`, `end_time`, `winner`) VALUES
('3ebd1700-5325-11f0-9f5f-aee3685c94d4', 2, 6, '2025-06-27 07:06:27', '2025-06-26 19:11:41', 'quicksilv3r'),
('bc0d153e-4778-452d-be6a-0d10c8368671', 2, 5, '2025-06-27 03:28:37', '2025-06-27 03:31:42', 'gorgeousz'),
('c7adc7ce-d046-4e0b-a8e7-b2bdb7d0900d', 2, 3, '2025-06-27 03:27:57', '2025-06-27 03:31:35', 'quicksilv3r'),
('d25bcd0b-dd27-43ad-8dbe-43760aafe29c', 2, 12, '2025-06-27 03:52:50', '2025-06-27 04:01:35', 'quicksilv3r'),
('fb984619-cc45-465a-94b7-a32a9f07201e', 2, 5, '2025-06-27 03:35:52', '2025-06-27 03:43:52', 'zefa');

-- --------------------------------------------------------

--
-- Table structure for table `players`
--

CREATE TABLE `players` (
  `username` varchar(30) NOT NULL,
  `is_admin` tinyint(1) NOT NULL DEFAULT '0',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `is_disabled` tinyint(1) NOT NULL DEFAULT '0'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `players`
--

INSERT INTO `players` (`username`, `is_admin`, `created_at`, `is_disabled`) VALUES
('gorgeousz', 0, '2025-06-26 04:48:23', 0),
('jaredz', 0, '2025-06-26 04:49:35', 0),
('kiel', 0, '2025-06-27 03:38:19', 1),
('quicksilv3r', 0, '2025-05-18 02:51:57', 0),
('roxiee', 0, '2025-05-16 02:09:18', 0),
('sh4necap', 0, '2025-06-26 04:49:16', 0),
('silent', 1, '2025-05-18 02:59:52', 0),
('zefa', 0, '2025-06-26 04:43:19', 0);

-- --------------------------------------------------------

--
-- Stand-in structure for view `player_stats`
-- (See below for the actual view)
--
CREATE TABLE `player_stats` (
`username` varchar(30)
,`no_of_games_played` int
,`no_of_wins` int
,`created_at` timestamp
);

-- --------------------------------------------------------

--
-- Table structure for table `settings`
--

CREATE TABLE `settings` (
  `id` int NOT NULL,
  `default_wait_time` int NOT NULL DEFAULT '10',
  `default_round_duration` int NOT NULL DEFAULT '30',
  `wait_time` int NOT NULL,
  `round_duration` int NOT NULL,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `settings`
--

INSERT INTO `settings` (`id`, `default_wait_time`, `default_round_duration`, `wait_time`, `round_duration`, `updated_at`) VALUES
(1, 10, 30, 10, 20, '2025-06-27 03:28:23');

-- --------------------------------------------------------

--
-- Structure for view `player_stats`
--
DROP TABLE IF EXISTS `player_stats`;

CREATE ALGORITHM=UNDEFINED DEFINER=`root`@`localhost` SQL SECURITY DEFINER VIEW `player_stats`  AS SELECT `players`.`username` AS `username`, `get_no_of_games_played`(`players`.`username`) AS `no_of_games_played`, `get_no_of_wins`(`players`.`username`) AS `no_of_wins`, `players`.`created_at` AS `created_at` FROM `players` ;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `auth`
--
ALTER TABLE `auth`
  ADD PRIMARY KEY (`username`);

--
-- Indexes for table `gameplayers`
--
ALTER TABLE `gameplayers`
  ADD PRIMARY KEY (`game`,`player`),
  ADD KEY `player` (`player`);

--
-- Indexes for table `games`
--
ALTER TABLE `games`
  ADD PRIMARY KEY (`id`),
  ADD KEY `winner` (`winner`);

--
-- Indexes for table `players`
--
ALTER TABLE `players`
  ADD PRIMARY KEY (`username`);

--
-- Indexes for table `settings`
--
ALTER TABLE `settings`
  ADD PRIMARY KEY (`id`);

--
-- Constraints for dumped tables
--

--
-- Constraints for table `gameplayers`
--
ALTER TABLE `gameplayers`
  ADD CONSTRAINT `gameplayers_ibfk_1` FOREIGN KEY (`game`) REFERENCES `games` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `gameplayers_ibfk_2` FOREIGN KEY (`player`) REFERENCES `players` (`username`) ON DELETE RESTRICT ON UPDATE CASCADE;

--
-- Constraints for table `games`
--
ALTER TABLE `games`
  ADD CONSTRAINT `games_ibfk_1` FOREIGN KEY (`winner`) REFERENCES `players` (`username`) ON DELETE RESTRICT ON UPDATE CASCADE;

--
-- Constraints for table `players`
--
ALTER TABLE `players`
  ADD CONSTRAINT `players_ibfk_1` FOREIGN KEY (`username`) REFERENCES `auth` (`username`) ON DELETE RESTRICT ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
