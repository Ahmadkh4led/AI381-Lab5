# Azure AKS Cost Estimate – AI381 Lab 5

## Purpose
This document provides an illustrative monthly cost estimate
for deploying the Student Churn Prediction API on Azure Kubernetes
Service (AKS).

The project was tested locally on Minikube. No Azure resources
were provisioned for this lab.

## Assumptions

- Region: UAE North (illustrative; verify regional availability and pricing).
- AKS pricing tier: Free (development and testing).
- Operating system: Linux.
- Worker nodes: 2.
- VM size: Standard D2ps v5.
- Estimated runtime: 730 hours per month.
- Pricing: Pay-as-you-go, without reservations or discounts.

## Estimated Monthly Compute Cost

| Resource | Quantity | Monthly unit price | Monthly estimate |
|---|---:|---:|---:|
| Standard D2ps v5 Linux VM | 2 | $56.21 | $112.42 |
| AKS Free cluster management | 1 | $0.00 | $0.00 |
| **Estimated compute subtotal** | | | **$112.42** |

The VM price is an illustrative published price. Actual pricing
depends on region, availability, operating system, and agreement.

## Additional Costs Not Included

The following resources may add to the monthly bill:

- Managed disks attached to worker nodes.
- Load Balancer and public IP address.
- Outbound network bandwidth.
- Azure Monitor and Log Analytics ingestion and retention.
- Container registry storage and data transfer.
- Backup and other optional services.

These costs depend on actual usage and configuration and are
not included in the compute subtotal.

## Standard Tier Alternative

For a production cluster requiring the AKS Standard uptime SLA,
cluster-management charges may apply in addition to infrastructure
costs. The Standard tier has historically been listed at $0.10
per cluster-hour, approximately $73 per 730-hour month.

Using that illustrative rate, the subtotal would be:

- Worker nodes: $112.42/month
- AKS Standard management: approximately $73/month
- Subtotal before additional resources: approximately $185.42/month

Verify the current rate before deployment.

## Cost Optimization

- Use the AKS Free tier for development and testing.
- Stop or delete unused development resources.
- Use autoscaling carefully and monitor node count.
- Select VM sizes based on actual CPU and memory requirements.
- Review Azure Cost Management regularly.
- Consider reservations or savings plans only for stable workloads.

## Limitations

This is an illustrative estimate, not a formal Azure quotation
or an actual bill. Prices vary by region, date, usage, and
subscription agreement.

Use the official Azure Pricing Calculator for a deployment-specific
estimate:

https://azure.microsoft.com/pricing/calculator/

## References

- Azure Kubernetes Service pricing:
  https://azure.microsoft.com/pricing/details/kubernetes-service/
- AKS pricing tiers:
  https://learn.microsoft.com/azure/aks/free-standard-pricing-tiers
- Azure Linux VM pricing:
  https://azure.microsoft.com/pricing/details/virtual-machines/linux/
