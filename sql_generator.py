from schema_reader import get_schema

schema = get_schema()

def generate_sql(user_input):
    user_input = user_input.lower()
    # =========================
    # ADVANCED ANALYTICS QUERIES
    # =========================

    if "average orders per customer" in user_input:
        return """
        SELECT AVG(OrderCount) AS AverageOrdersPerCustomer
        FROM (
            SELECT CustomerID, COUNT(*) AS OrderCount
            FROM Orders
            GROUP BY CustomerID
        ) AS CustomerOrders;
        """

    if "top 5 customers by orders" in user_input:
        return """
        SELECT CustomerID,
               COUNT(*) AS TotalOrders
        FROM Orders
        GROUP BY CustomerID
        ORDER BY TotalOrders DESC
        LIMIT 5;
        """

    if "top 10 customers by orders" in user_input:
        return """
        SELECT CustomerID,
               COUNT(*) AS TotalOrders
        FROM Orders
        GROUP BY CustomerID
        ORDER BY TotalOrders DESC
        LIMIT 10;
        """

    if "customer with highest orders" in user_input:
        return """
        SELECT CustomerID,
               COUNT(*) AS TotalOrders
        FROM Orders
        GROUP BY CustomerID
        ORDER BY TotalOrders DESC
        LIMIT 1;
        """

    if "total orders by country" in user_input:
        return """
        SELECT c.Country,
               COUNT(o.OrderID) AS TotalOrders
        FROM Customers c
        JOIN Orders o
            ON c.CustomerID = o.CustomerID
        GROUP BY c.Country
        ORDER BY TotalOrders DESC;
        """

    if "total sales by country" in user_input:
        return """
        SELECT c.Country,
               SUM(od.UnitPrice * od.Quantity) AS TotalSales
        FROM Customers c
        JOIN Orders o
            ON c.CustomerID = o.CustomerID
        JOIN OrderDetails od
            ON o.OrderID = od.OrderID
        GROUP BY c.Country
        ORDER BY TotalSales DESC;
        """

    if "highest selling products" in user_input:
        return """
        SELECT ProductID,
               SUM(Quantity) AS TotalSold
        FROM OrderDetails
        GROUP BY ProductID
        ORDER BY TotalSold DESC
        LIMIT 10;
        """

    if "top 5 products by sales" in user_input:
        return """
        SELECT ProductID,
               SUM(UnitPrice * Quantity) AS Revenue
        FROM OrderDetails
        GROUP BY ProductID
        ORDER BY Revenue DESC
        LIMIT 5;
        """

    if "monthly sales" in user_input:
        return """
        SELECT MONTH(o.OrderDate) AS Month,
               SUM(od.UnitPrice * od.Quantity) AS Sales
        FROM Orders o
        JOIN OrderDetails od
            ON o.OrderID = od.OrderID
        GROUP BY MONTH(o.OrderDate)
        ORDER BY Month;
        """

    if "average product price" in user_input:
        return """
        SELECT AVG(UnitPrice) AS AveragePrice
        FROM Products;
        """

    # =========================
    # COUNT
    # =========================

    if "count" in user_input:
        for table in schema.keys():
            if table.lower() in user_input:
                return f"""
                SELECT COUNT(*) AS Total_Count
                FROM {table};
                """

    # =========================
    # AVG
    # =========================

    if "average" in user_input or "avg" in user_input:
        for table, columns in schema.items():
            if table.lower() in user_input:
                for col in columns:
                    if col.lower() in user_input:
                        return f"""
                        SELECT AVG({col}) AS Average_Value
                        FROM {table};
                        """

    # =========================
    # SUM
    # =========================

    if "sum" in user_input or "total" in user_input:
        for table, columns in schema.items():
            if table.lower() in user_input:
                for col in columns:
                    if col.lower() in user_input:
                        return f"""
                        SELECT SUM({col}) AS Total_Sum
                        FROM {table};
                        """

    # =========================
    # MAX
    # =========================

    if "max" in user_input or "maximum" in user_input:
        for table, columns in schema.items():
            if table.lower() in user_input:
                for col in columns:
                    if col.lower() in user_input:
                        return f"""
                        SELECT MAX({col}) AS Maximum_Value
                        FROM {table};
                        """

    # =========================
    # MIN
    # =========================

    if "min" in user_input or "minimum" in user_input:
        for table, columns in schema.items():
            if table.lower() in user_input:
                for col in columns:
                    if col.lower() in user_input:
                        return f"""
                        SELECT MIN({col}) AS Minimum_Value
                        FROM {table};
                        """

    # =========================
    # NORMAL SELECT
    # =========================

    selected_table = None
    selected_columns = []

    for table in schema.keys():
        if table.lower() in user_input:
            selected_table = table
            break

    if not selected_table:
        return "SELECT 'Table not found';"

    for column in schema[selected_table]:
        if column.lower() in user_input:
            selected_columns.append(column)

    if not selected_columns:
        return f"""
        SELECT *
        FROM {selected_table}
        LIMIT 10;
        """

    cols = ", ".join(selected_columns)

    return f"""
    SELECT {cols}
    FROM {selected_table}
    LIMIT 10;
    """