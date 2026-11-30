CREATE DATABASE IF NOT EXISTS floripa_urbana
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE floripa_urbana;
 
CREATE TABLE IF NOT EXISTS usuarios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(120) NOT NULL,
  email VARCHAR(190) NOT NULL UNIQUE,
  senha VARCHAR(255) NOT NULL,
  is_admin TINYINT(1) NOT NULL DEFAULT 0,
  banido TINYINT(1) NOT NULL DEFAULT 0,
  criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

 
CREATE TABLE IF NOT EXISTS pontos_turisticos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(150) NOT NULL,
  descricao TEXT NOT NULL,
  latitude DECIMAL(10, 7) NOT NULL,
  longitude DECIMAL(10, 7) NOT NULL,
  imagem VARCHAR(255),
  criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS avaliacoes_locais (
  id INT AUTO_INCREMENT PRIMARY KEY,
  local_id INT NOT NULL,
  usuario_id INT NOT NULL,
  nome VARCHAR(120) NOT NULL,
  nota TINYINT NOT NULL,
  comentario TEXT NOT NULL,
  criada_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  INDEX idx_avaliacoes_local (local_id),
  CONSTRAINT fk_avaliacoes_usuario FOREIGN KEY (usuario_id)
    REFERENCES usuarios(id) ON DELETE CASCADE
);

-- Contas de demonstração para a apresentação.
-- Admin: adm@1.com | Senha: 1405
-- Comum: usu@1.com | Senha: 1903
-- As senhas são armazenadas como hash para o login do aplicativo.
UPDATE usuarios
SET email = CASE email
  WHEN 'adm@.com' THEN 'adm@1.com'
  WHEN 'usu@.com' THEN 'usu@1.com'
  ELSE email
END
WHERE email IN ('adm@.com', 'usu@.com');

INSERT INTO usuarios (nome, email, senha, is_admin, banido) VALUES
  ('Conta Admin Demo', 'adm@1.com', 'scrypt:32768:8:1$N5P4QQ3KAf4jvZBn$4fd59a9f98530c68972281c46d31a2e67e89712315cf08f332053ac0f03dd61202989b42831f751cc7376316b2cb043e48766009274aa636de01d91cee220526', 1, 0),
  ('Conta Visitante Demo', 'usu@1.com', 'scrypt:32768:8:1$q2Uo2H8V1Z9eID7D$8f767aba2128e45368700f0c59397a3aa2eec705f7482d1bee527bd5643d7b23194dd1ffe67af51d55cecc796864b3d68d9aae2416143d258ff13d00e0f282e0', 0, 0)
ON DUPLICATE KEY UPDATE
  nome = VALUES(nome),
  senha = VALUES(senha),
  is_admin = VALUES(is_admin),
  banido = 0;

