CREATE DATABASE IF NOT EXISTS achados_perdidos;
USE achados_perdidos;

CREATE TABLE itens (
	id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(100) NOT NULL,
	descricao TEXT,
    local_encontrado VARCHAR(100) NOT NULL,
	data_encontro DATE NOT NULL,
    status ENUM('Disponível', 'Devolvido') NOT NULL DEFAULT 'Disponível',
    retirado_por VARCHAR(100) DEFAULT NULL
);

INSERT INTO itens (titulo, descricao, local_encontrado, data_encontro) VALUES
('Garrafa Térmica Azul', 'Marca Stanley com adesivo de foguete', 'Quadra de Esportes', '2026-11-20'),
('Caderno de Cálculo', 'Capa Preta', 'Laboratório 03', '2026-11-21'),
('Casaco Moletom Cinza', 'Tamanho M', 'Auditório', '2026-11-22');