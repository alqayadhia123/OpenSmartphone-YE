PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS components (
  component_id TEXT PRIMARY KEY,
  category TEXT NOT NULL,
  reference TEXT NOT NULL,
  description TEXT NOT NULL,
  value TEXT NOT NULL,
  manufacturer TEXT NOT NULL,
  mpn TEXT NOT NULL,
  footprint_candidate TEXT NOT NULL,
  datasheet_url TEXT NOT NULL,
  license_or_provenance TEXT NOT NULL,
  status TEXT NOT NULL CHECK(status IN ('NOT_SELECTED','GENERIC_TRAINING_ONLY','DATASHEET_VERIFIED','APPROVED_FOR_PROTOTYPE','OBSOLETE')),
  project_use TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_components_category ON components(category);
CREATE INDEX IF NOT EXISTS idx_components_status ON components(status);
