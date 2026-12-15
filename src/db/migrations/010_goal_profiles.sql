-- 010_goal_profiles.sql: Goal profiles (bulk/cut/maintain x training/day-off) + active profile setting
CREATE TABLE IF NOT EXISTS goal_profiles (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    profile     TEXT    NOT NULL,  -- 'bulk' | 'cut' | 'maintain'
    is_day_off  INTEGER NOT NULL DEFAULT 0,
    kcal        REAL    NOT NULL,
    protein     REAL    NOT NULL,
    carbs       REAL    NOT NULL,
    fat         REAL    NOT NULL,
    created_at  TEXT    NOT NULL DEFAULT (datetime('now'))
);
CREATE UNIQUE INDEX IF NOT EXISTS uq_goal_profile ON goal_profiles (profile, is_day_off);
CREATE TABLE IF NOT EXISTS app_settings (
    key    TEXT PRIMARY KEY,
    value  TEXT NOT NULL
);
-- Migrate legacy defaults into the 'bulk' profile (current configuration belongs to bulk).
-- created_at is provided explicitly because Peewee creates the table without a SQL-level DEFAULT.
INSERT OR IGNORE INTO goal_profiles (profile, is_day_off, kcal, protein, carbs, fat, created_at)
    SELECT 'bulk', 0, kcal, protein, carbs, fat, datetime('now') FROM daily_goals WHERE is_default = 1;
INSERT OR IGNORE INTO goal_profiles (profile, is_day_off, kcal, protein, carbs, fat, created_at)
    SELECT 'bulk', 1, kcal, protein, carbs, fat, datetime('now') FROM daily_goals WHERE is_day_off_default = 1;
INSERT OR IGNORE INTO app_settings (key, value) VALUES ('active_profile', 'bulk');
