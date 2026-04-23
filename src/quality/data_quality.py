def validate_data(df):
    print("🔍 Running Data Quality Checks...")

    # 1. Null check
    if df.isnull().sum().sum() > 0:
        raise Exception("❌ Missing values found")

    # 2. Duplicate check
    if df.duplicated().sum() > 0:
        raise Exception("❌ Duplicate rows found")

    # 3. Business rules
    if (df["quantity"] <= 0).any():
        raise Exception("❌ Invalid quantity detected")

    if (df["price"] <= 0).any():
        raise Exception("❌ Invalid price detected")

    print("✅ All data quality checks passed!")