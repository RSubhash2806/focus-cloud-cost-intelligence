// Neo4j constraints for data integrity

// Ensure all costs are numeric
ALTER TABLE Cost ADD CONSTRAINT cost_positive CHECK (amount > 0);

// Ensure valid date format for billing periods
ALTER TABLE BillingPeriod ADD CONSTRAINT valid_start_date CHECK (start_date < end_date);

// Ensure resource names are not empty
ALTER TABLE Resource ADD CONSTRAINT resource_name_not_empty CHECK (name IS NOT NULL AND name <> '');
