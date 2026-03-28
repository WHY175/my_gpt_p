INSERT IGNORE INTO permissions(code, description) VALUES
('admin.users.view','View users'),
('admin.users.manage','Manage users'),
('admin.groups.view','View groups'),
('admin.groups.manage','Manage groups'),
('admin.permissions.view','View permissions'),
('admin.permissions.manage','Manage permissions'),
('testing.projects.view','View projects'),
('testing.projects.manage','Manage projects'),
('testing.cases.view','View cases'),
('testing.cases.manage','Manage cases'),
('testing.script.run','Run scripts');

INSERT IGNORE INTO groups_def(name, description) VALUES
('backend','Backend service group'),
('qa','QA testers'),
('ops','Operations');
