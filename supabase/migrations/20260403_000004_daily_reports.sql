-- Daily reports for consolidated day summaries from local and cloud sources.

CREATE TABLE IF NOT EXISTS daily_reports (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    report_date DATE NOT NULL UNIQUE,
    summary_markdown TEXT NOT NULL,
    highlights_json JSONB DEFAULT '[]'::jsonb,
    sources_json JSONB DEFAULT '[]'::jsonb,
    metadata JSONB DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ DEFAULT now(),
    updated_at TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_daily_reports_report_date
    ON daily_reports (report_date DESC);

CREATE INDEX IF NOT EXISTS idx_daily_reports_metadata
    ON daily_reports
    USING gin (metadata);

DROP TRIGGER IF EXISTS daily_reports_updated_at ON daily_reports;
CREATE TRIGGER daily_reports_updated_at
    BEFORE UPDATE ON daily_reports
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at();

ALTER TABLE daily_reports ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1
        FROM pg_policies
        WHERE schemaname = 'public'
          AND tablename = 'daily_reports'
          AND policyname = 'Service role full access'
    ) THEN
        CREATE POLICY "Service role full access"
            ON daily_reports
            FOR ALL
            USING (auth.role() = 'service_role');
    END IF;
END
$$;

GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.daily_reports TO service_role;
