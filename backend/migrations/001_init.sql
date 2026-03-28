CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(64) UNIQUE,
    password_hash VARCHAR(255),
    role VARCHAR(32) DEFAULT 'user'
);

CREATE TABLE IF NOT EXISTS groups_def (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(64) UNIQUE,
    description VARCHAR(255) DEFAULT ''
);

CREATE TABLE IF NOT EXISTS user_groups (
    user_id INT NOT NULL,
    group_id INT NOT NULL,
    PRIMARY KEY(user_id, group_id)
);

CREATE TABLE IF NOT EXISTS permissions (
    id INT PRIMARY KEY AUTO_INCREMENT,
    code VARCHAR(128) UNIQUE,
    description VARCHAR(255) DEFAULT ''
);

CREATE TABLE IF NOT EXISTS group_permissions (
    group_id INT NOT NULL,
    permission_id INT NOT NULL,
    PRIMARY KEY(group_id, permission_id)
);

CREATE TABLE IF NOT EXISTS api_projects (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(128),
    base_url VARCHAR(512),
    description VARCHAR(255) DEFAULT '',
    created_by INT NOT NULL
);

CREATE TABLE IF NOT EXISTS project_groups (
    project_id INT NOT NULL,
    group_id INT NOT NULL,
    PRIMARY KEY(project_id, group_id)
);

CREATE TABLE IF NOT EXISTS test_cases (
    id INT PRIMARY KEY AUTO_INCREMENT,
    project_id INT NOT NULL,
    name VARCHAR(128),
    method VARCHAR(16),
    path VARCHAR(255),
    headers_json TEXT,
    body_json TEXT,
    expected_status INT DEFAULT 200,
    created_by INT NOT NULL
);

CREATE TABLE IF NOT EXISTS test_case_groups (
    case_id INT NOT NULL,
    group_id INT NOT NULL,
    PRIMARY KEY(case_id, group_id)
);
