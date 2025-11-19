CREATE DATABASE IF NOT EXISTS busterblock_test CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
GRANT ALL PRIVILEGES ON busterblock_test.* TO 'api'@'%';
FLUSH PRIVILEGES;

USE busterblock_test;

SOURCE /docker-entrypoint-initdb.d/busterblock.ldd;
