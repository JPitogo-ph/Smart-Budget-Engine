from enum import StrEnum

class Currency(StrEnum):
    PHP = "PHP"
    USD = "USD"

class RecurrenceFrequency(StrEnum):
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    SEMI_ANNUALLY = "semi_annually"
    ANNUALLY = "annually"
    