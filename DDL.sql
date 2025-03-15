-- Group: 20
-- Members: Yasser Hernandez, Anish Ramanadham
-- Citation for all code below.
-- Date: 02/19/2025
-- Created as per instructions provided in CS340 Class: Activity 4 - Creating Database Intersection Tables
-- Source URL: https://canvas.oregonstate.edu/courses/1987790/pages/activity-4-creating-database-intersection-tables?module_item_id=25022987

-- phpMyAdmin SQL Dump
-- version 5.2.1-1.el9.remi
-- https://www.phpmyadmin.net/
--
-- Host: localhost
-- Generation Time: Feb 19, 2025 at 05:31 PM
-- Server version: 10.11.10-MariaDB-log
-- PHP Version: 8.4.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";
SET FOREIGN_KEY_CHECKS=0;
SET AUTOCOMMIT=0;

--
-- Table structure for table `Artists`
--

CREATE TABLE `Artists` (
  `artistId` int(11) NOT NULL,
  `artistName` varchar(255) NOT NULL,
  `artistBio` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COLLATE=utf8mb3_general_ci;

--
-- Dumping data for table `Artists`
--

INSERT INTO `Artists` (`artistId`, `artistName`, `artistBio`) VALUES
(1, 'Breaking Benjamin', 'American rock band'),
(2, 'Mago de Oz', 'Spanish folk metal band'),
(3, 'Johnny Cash', 'American country singer'),
(4, 'Mumford & Sons', 'British folk rock band');

-- --------------------------------------------------------

--
-- Table structure for table `ArtistSongs`
--

CREATE TABLE `ArtistSongs` (
  `artistId` int(11) NOT NULL,
  `songId` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COLLATE=utf8mb3_general_ci;

--
-- Dumping data for table `ArtistSongs`
--

INSERT INTO `ArtistSongs` (`artistId`, `songId`) VALUES
(1, 2),
(2, 1),
(3, 4),
(4, 3);

-- --------------------------------------------------------

--
-- Table structure for table `Playlists`
--

CREATE TABLE `Playlists` (
  `playlistId` int(11) NOT NULL,
  `playlistTitle` varchar(255) NOT NULL DEFAULT 'Untitled',
  `userId` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COLLATE=utf8mb3_general_ci;

--
-- Dumping data for table `Playlists`
--

INSERT INTO `Playlists` (`playlistId`, `playlistTitle`, `userId`) VALUES
(1, 'American Music', 2),
(2, 'European Music', 1),
(3, 'All Music', 3);

-- --------------------------------------------------------

--
-- Table structure for table `PlaylistSongs`
--

CREATE TABLE `PlaylistSongs` (
  `playlistSongsId` int(11) NOT NULL,
  `playlistId` int(11) NOT NULL,
  `songId` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COLLATE=utf8mb3_general_ci;

--
-- Dumping data for table `PlaylistSongs`
--

INSERT INTO `PlaylistSongs` (`playlistSongsId`, `playlistId`, `songId`) VALUES
(1, 1, 2),
(2, 1, 4),
(3, 2, 1),
(4, 2, 3),
(5, 3, 1),
(6, 3, 2),
(7, 3, 3),
(8, 3, 4);

-- --------------------------------------------------------

--
-- Table structure for table `Songs`
--

CREATE TABLE `Songs` (
  `songId` int(11) NOT NULL,
  `title` varchar(255) NOT NULL,
  `duration` time NOT NULL,
  `releaseDate` date NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COLLATE=utf8mb3_general_ci;

--
-- Dumping data for table `Songs`
--

INSERT INTO `Songs` (`songId`, `title`, `duration`, `releaseDate`) VALUES
(1, 'Satania', '08:13:00', '2000-05-14'),
(2, 'I Will Not Bow', '03:36:00', '2009-09-29'),
(3, 'Hopeless Wanderer', '05:07:00', '2013-08-04'),
(4, "Ain\'t No Grave", '02:53:00', '2010-02-23');

-- --------------------------------------------------------

--
-- Table structure for table `Users`
--

CREATE TABLE `Users` (
  `userId` int(11) NOT NULL,
  `username` varchar(255) NOT NULL,
  `firstName` varchar(255) DEFAULT NULL,
  `lastName` varchar(255) DEFAULT NULL,
  `userBio` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3 COLLATE=utf8mb3_general_ci;

--
-- Dumping data for table `Users`
--

INSERT INTO `Users` (`userId`, `username`, `firstName`, `lastName`, `userBio`) VALUES
(1, 'yasserD', 'Yasser', 'Hernandez', 'Music enthusiast'),
(2, 'Anish22', 'Anish', 'Ramanadham', 'Music connoisseur'),
(3, 'Qjones', 'Quincy', 'Jones', 'Music Producer');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `Artists`
--
ALTER TABLE `Artists`
  ADD PRIMARY KEY (`artistId`);

--
-- Indexes for table `ArtistSongs`
--
ALTER TABLE `ArtistSongs`
  ADD PRIMARY KEY (`artistId`,`songId`),
  ADD KEY `fk_Artists_has_Songs_Songs1_idx` (`songId`),
  ADD KEY `fk_Artists_has_Songs_Artists1_idx` (`artistId`);

--
-- Indexes for table `Playlists`
--
ALTER TABLE `Playlists`
  ADD PRIMARY KEY (`playlistId`),
  ADD KEY `fk_Playlists_Users_idx` (`userId`);

--
-- Indexes for table `PlaylistSongs`
--
ALTER TABLE `PlaylistSongs`
  ADD PRIMARY KEY (`playlistSongsId`),
  ADD KEY `fk_Playlists_has_Songs_Songs1_idx` (`songId`),
  ADD KEY `fk_Playlists_has_Songs_Playlists1_idx` (`playlistId`);

--
-- Indexes for table `Songs`
--
ALTER TABLE `Songs`
  ADD PRIMARY KEY (`songId`);

--
-- Indexes for table `Users`
--
ALTER TABLE `Users`
  ADD PRIMARY KEY (`userId`),
  ADD UNIQUE KEY `username_UNIQUE` (`username`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `Artists`
--
ALTER TABLE `Artists`
  MODIFY `artistId` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `Playlists`
--
ALTER TABLE `Playlists`
  MODIFY `playlistId` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `PlaylistSongs`
--
ALTER TABLE `PlaylistSongs`
  MODIFY `playlistSongsId` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `Songs`
--
ALTER TABLE `Songs`
  MODIFY `songId` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `Users`
--
ALTER TABLE `Users`
  MODIFY `userId` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `ArtistSongs`
--
ALTER TABLE `ArtistSongs`
  ADD CONSTRAINT `fk_artistId` FOREIGN KEY (`artistId`) REFERENCES `Artists` (`artistId`) ON DELETE CASCADE ON UPDATE NO ACTION,
  ADD CONSTRAINT `fk_songId` FOREIGN KEY (`songId`) REFERENCES `Songs` (`songId`) ON DELETE CASCADE ON UPDATE NO ACTION;

--
-- Constraints for table `Playlists`
--
ALTER TABLE `Playlists`
  ADD CONSTRAINT `fk_userId` FOREIGN KEY (`userId`) REFERENCES `Users` (`userId`) ON DELETE SET NULL ON UPDATE SET NULL;

--
-- Constraints for table `PlaylistSongs`
--
ALTER TABLE `PlaylistSongs`
  ADD CONSTRAINT `fk_PlaylistSongs_Playlists1` FOREIGN KEY (`playlistId`) REFERENCES `Playlists` (`playlistId`) ON DELETE CASCADE ON UPDATE NO ACTION,
  ADD CONSTRAINT `fk_PlaylistsSongs_Songs1` FOREIGN KEY (`songId`) REFERENCES `Songs` (`songId`) ON DELETE CASCADE ON UPDATE NO ACTION;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

SET FOREIGN_KEY_CHECKS=1;
COMMIT;