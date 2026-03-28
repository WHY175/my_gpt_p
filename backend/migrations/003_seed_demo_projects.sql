INSERT IGNORE INTO api_projects(id, name, base_url, description, created_by)
VALUES (1, 'User Center API', 'https://httpbin.org', 'Sample API project', 1);

INSERT IGNORE INTO project_groups(project_id, group_id)
SELECT 1, id FROM groups_def WHERE name='backend';

INSERT IGNORE INTO project_groups(project_id, group_id)
SELECT 1, id FROM groups_def WHERE name='qa';

INSERT IGNORE INTO test_cases(id, project_id, name, method, path, headers_json, body_json, expected_status, created_by)
VALUES (1, 1, 'Get user profile', 'GET', '/get', '{"X-Test":"demo"}', '{}', 200, 1);

INSERT IGNORE INTO test_case_groups(case_id, group_id)
SELECT 1, id FROM groups_def WHERE name='backend';

INSERT IGNORE INTO test_case_groups(case_id, group_id)
SELECT 1, id FROM groups_def WHERE name='qa';
