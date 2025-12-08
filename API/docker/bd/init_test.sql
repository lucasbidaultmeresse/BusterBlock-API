CREATE DATABASE IF NOT EXISTS busterblock_test CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE busterblock_test;

SOURCE /docker-entrypoint-initdb.d/busterblock.ldd;
SOURCE /docker-entrypoint-initdb.d/busterblock.lmd;
