# Cloud Cost Knowledge Graph Ontology

## Entities

### Cost Entities
- **ServiceCost**: Represents cost associated with a service
- **ResourceCost**: Cost of individual cloud resources
- **Account**: Cloud account/subscription

### Resource Entities
- **Service**: AWS/Azure/GCP service (e.g., EC2, Storage)
- **Resource**: Individual infrastructure resources
- **Region**: Geographic region

### Time Entities
- **BillingPeriod**: Monthly billing period
- **TimePoint**: Specific time in cost data

## Relationships
- `INCURS`: Service incurs cost
- `USES`: Account uses service
- `LOCATED_IN`: Resource located in region
- `BILLED_IN`: Cost billed in period
