DROP TABLE IF EXISTS `accountbooks`;
CREATE TABLE `accountbooks` (
  id int NOT NULL AUTO_INCREMENT COMMENT 'サロゲートキー',
  date date NOT NULL COMMENT '日付',
  type int not null COMMENT '種別',
  breakdown VARCHAR(32) not null COMMENT '内訳',
  amount int not null COMMENT '金額',
  PRIMARY KEY (`id`)
);