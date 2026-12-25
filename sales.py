
import streamlit as st
import pandas as pd
import hashlib

from core.db_connection import get_connection


def import_sales():

    st.title("Sales Management")

    import_tab, add_tab, view_tab = st.tabs(
        ["Import Existing Sales", "Add New Sale", "View Sales"]
    )

    # ---------------- IMPORT EXISTING SALES ----------------

    with import_tab:

        st.subheader("Import Sales from CSV")

        if st.button("Import Existing Sales"):

            connection = None
            cursor = None

            try:
                df = pd.read_csv(
                    "Retail_Sales_Dataset 2023-2025.csv"
                )

                required_columns = [
                    "Product", "Date", "City", "Store",
                    "Quantity", "Unit_Price", "Discount_Percent",
                    "Total_Sales", "Payment_Mode", "Customer_Type"
                ]

                missing_columns = [
                    col for col in required_columns
                    if col not in df.columns
                ]

                if missing_columns:
                    st.error(
                        "Missing CSV columns: "
                        + ", ".join(missing_columns)
                    )

                elif df.empty:
                    st.warning("CSV file contains no sales records.")

                else:

                    connection = get_connection()

                    if connection is None:
                        st.error("Database connection failed!")

                    else:

                        cursor = connection.cursor()

                        cursor.execute(
                            """
                            SELECT product_id, product_name
                            FROM products
                            """
                        )

                        products = {
                            name: product_id
                            for product_id, name in cursor.fetchall()
                        }

                        inserted = 0
                        skipped = 0

                        for _, row in df.iterrows():

                            product_name = str(
                                row["Product"]
                            ).strip()

                            if not product_name or product_name not in products:
                                skipped += 1
                                continue

                            sale_date = pd.to_datetime(
                                row["Date"],
                                dayfirst=True,
                                errors="coerce"
                            )

                            if pd.isna(sale_date):
                                skipped += 1
                                continue

                            try:
                                quantity_value = float(row["Quantity"])
                                unit_price = float(row["Unit_Price"])
                                discount = float(row["Discount_Percent"])
                                total_sales = float(row["Total_Sales"])

                                if (
                                    quantity_value <= 0
                                    or not quantity_value.is_integer()
                                    or unit_price <= 0
                                    or discount < 0
                                    or discount > 100
                                    or total_sales < 0
                                    or not all(
                                        pd.notna(value)
                                        for value in [
                                            quantity_value,
                                            unit_price,
                                            discount,
                                            total_sales
                                        ]
                                    )
                                ):
                                    skipped += 1
                                    continue

                                quantity = int(quantity_value)

                                city = str(row["City"]).strip()
                                store = str(row["Store"]).strip()
                                payment_mode = str(
                                    row["Payment_Mode"]
                                ).strip()
                                customer_type = str(
                                    row["Customer_Type"]
                                ).strip()

                                if (
                                    not city or city.lower() == "nan"
                                    or not store or store.lower() == "nan"
                                    or not payment_mode or payment_mode.lower() == "nan"
                                    or not customer_type or customer_type.lower() == "nan"
                                ):
                                    skipped += 1
                                    continue

                            except (ValueError, TypeError, OverflowError):
                                skipped += 1
                                continue

                            row_data = "|".join(
                                str(row[column])
                                for column in df.columns
                            )

                            source_key = hashlib.sha256(
                                row_data.encode("utf-8")
                            ).hexdigest()

                            cursor.execute(
                                """
                                INSERT IGNORE INTO sales
                                (
                                    product_id, sale_date, city, store,
                                    quantity, unit_price, discount_percent,
                                    total_sales, payment_mode, customer_type,
                                    source_key
                                )
                                VALUES (%s, %s, %s, %s, %s, %s, %s,
                                        %s, %s, %s, %s)
                                """,
                                (
                                    products[product_name],
                                    sale_date.date(),
                                    city,
                                    store,
                                    quantity,
                                    unit_price,
                                    discount,
                                    total_sales,
                                    payment_mode,
                                    customer_type,
                                    source_key
                                )
                            )

                            if cursor.rowcount == 1:
                                inserted += 1
                            else:
                                skipped += 1

                        connection.commit()

                        st.success("Sales import completed!")

                        col1, col2 = st.columns(2)

                        with col1:
                            st.metric(
                                "New Records Imported",
                                inserted
                            )

                        with col2:
                            st.metric(
                                "Skipped Records",
                                skipped
                            )

            except FileNotFoundError:
                st.error("CSV file not found in project folder.")

            except Exception as e:

                if connection:
                    connection.rollback()

                st.error(f"Import failed: {e}")

            finally:

                if cursor:
                    cursor.close()

                if connection:
                    connection.close()

    # ---------------- ADD NEW SALE ----------------

    with add_tab:

        st.subheader("Add New Sale")

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                st.error("Database connection failed!")

            else:

                cursor = connection.cursor(dictionary=True)

                cursor.execute(
                    """
                    SELECT product_id, product_name, price, stock_quantity
                    FROM products
                    ORDER BY product_name
                    """
                )

                products = cursor.fetchall()

        except Exception as e:
            st.error(f"Unable to load products: {e}")
            products = []

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

        if not products:
            st.warning("No products found. Please add products first.")

        else:

            product_options = {
                p["product_name"]: p
                for p in products
                if int(p["stock_quantity"]) > 0
            }

            if not product_options:
                st.warning("No products are currently in stock.")

            else:

                with st.form("new_sale_form"):

                    product_name = st.selectbox(
                        "Select Product",
                        list(product_options.keys())
                    )

                    selected_product = product_options[product_name]

                    st.info(
                        f"Available Stock: "
                        f"{selected_product['stock_quantity']}"
                    )

                    col1, col2 = st.columns(2)

                    with col1:

                        sale_date = st.date_input("Sale Date")

                        quantity = st.number_input(
                            "Quantity",
                            min_value=1,
                            max_value=int(
                                selected_product["stock_quantity"]
                            ),
                            step=1
                        )

                        city = st.text_input("City")

                        store = st.text_input("Store")

                    with col2:

                        unit_price = float(selected_product["price"])

                        st.number_input(
                            "Unit Price (₹)",
                            value=unit_price,
                            disabled=True
                        )

                        discount = st.number_input(
                            "Discount (%)",
                            min_value=0.0,
                            max_value=100.0,
                            value=0.0,
                            step=1.0
                        )

                        payment_mode = st.selectbox(
                            "Payment Mode",
                            ["Cash", "Card", "UPI", "Online"]
                        )

                        customer_type = st.selectbox(
                            "Customer Type",
                            ["New", "Returning"]
                        )

                    total_sales = (
                        quantity * unit_price
                        * (1 - discount / 100)
                    )

                    st.write(
                        f"**Total Sale Amount: ₹ {total_sales:,.2f}**"
                    )

                    submitted = st.form_submit_button(
                        "Save Sale",
                        use_container_width=True
                    )

                if submitted:

                    if not city.strip() or not store.strip():
                        st.error("Please enter City and Store.")

                    elif quantity <= 0:
                        st.error("Quantity must be greater than zero.")

                    elif discount < 0 or discount > 100:
                        st.error("Discount must be between 0 and 100.")

                    else:

                        connection = None
                        cursor = None

                        try:
                            connection = get_connection()

                            if connection is None:
                                st.error("Database connection failed!")

                            else:

                                cursor = connection.cursor()

                                # Lock product row and check latest stock.

                                cursor.execute(
                                    """
                                    SELECT price, stock_quantity
                                    FROM products
                                    WHERE product_id = %s
                                    FOR UPDATE
                                    """,
                                    (selected_product["product_id"],)
                                )

                                current_product = cursor.fetchone()

                                if current_product is None:

                                    connection.rollback()
                                    st.error("Selected product not found.")

                                else:

                                    current_price = float(
                                        current_product[0]
                                    )

                                    current_stock = int(
                                        current_product[1]
                                    )

                                    if current_price <= 0:

                                        connection.rollback()
                                        st.error(
                                            "Invalid product price."
                                        )

                                    elif current_stock < quantity:

                                        connection.rollback()
                                        st.error(
                                            f"Insufficient stock! "
                                            f"Available stock: {current_stock}"
                                        )

                                    else:

                                        final_total = (
                                            quantity
                                            * current_price
                                            * (1 - discount / 100)
                                        )

                                        cursor.execute(
                                            """
                                            INSERT INTO sales
                                            (
                                                product_id, sale_date, city,
                                                store, quantity, unit_price,
                                                discount_percent, total_sales,
                                                payment_mode, customer_type
                                            )
                                            VALUES (%s, %s, %s, %s, %s,
                                                    %s, %s, %s, %s, %s)
                                            """,
                                            (
                                                selected_product["product_id"],
                                                sale_date,
                                                city.strip(),
                                                store.strip(),
                                                int(quantity),
                                                current_price,
                                                discount,
                                                final_total,
                                                payment_mode,
                                                customer_type
                                            )
                                        )

                                        cursor.execute(
                                            """
                                            UPDATE products
                                            SET stock_quantity =
                                                stock_quantity - %s
                                            WHERE product_id = %s
                                            """,
                                            (
                                                int(quantity),
                                                selected_product["product_id"]
                                            )
                                        )

                                        connection.commit()

                                        st.success(
                                            "New Sale Added Successfully!"
                                        )

                                        st.info(
                                            f"Remaining Stock: "
                                            f"{current_stock - quantity}"
                                        )

                                        st.rerun()

                        except Exception as e:

                            if connection:
                                connection.rollback()

                            st.error(
                                f"Sale could not be saved: {e}"
                            )

                        finally:

                            if cursor:
                                cursor.close()

                            if connection:
                                connection.close()

    # ---------------- VIEW AND DELETE SALES ----------------

    with view_tab:

        st.subheader("All Sales Records")

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                st.error("Database connection failed!")

            else:

                cursor = connection.cursor(dictionary=True)

                cursor.execute(
                    """
                    SELECT
                        s.sale_id,
                        p.product_name,
                        s.sale_date,
                        s.city,
                        s.store,
                        s.quantity,
                        s.unit_price,
                        s.discount_percent,
                        s.total_sales,
                        s.payment_mode,
                        s.customer_type
                    FROM sales s
                    LEFT JOIN products p
                    ON s.product_id = p.product_id
                    ORDER BY s.sale_id DESC
                    """
                )

                sales_data = cursor.fetchall()

                if sales_data:

                    sales_df = pd.DataFrame(sales_data)

                    st.metric(
                        "Total Sales Records",
                        len(sales_df)
                    )

                    st.dataframe(
                        sales_df,
                        use_container_width=True,
                        hide_index=True
                    )

                else:
                    st.info("No sales records found.")

                st.divider()
                st.subheader("Delete Manual Sale")

                # Only manually added sales can be deleted here.

                cursor.execute(
                    """
                    SELECT
                        s.sale_id,
                        s.product_id,
                        p.product_name,
                        s.quantity,
                        s.total_sales
                    FROM sales s
                    JOIN products p
                    ON s.product_id = p.product_id
                    WHERE s.source_key IS NULL
                    ORDER BY s.sale_id DESC
                    """
                )

                manual_sales = cursor.fetchall()

                if manual_sales:

                    sale_options = {
                        f"Sale ID: {s['sale_id']} | "
                        f"{s['product_name']} | "
                        f"₹ {s['total_sales']}": s
                        for s in manual_sales
                    }

                    selected_label = st.selectbox(
                        "Select Sale to Delete",
                        list(sale_options.keys())
                    )

                    selected_sale = sale_options[selected_label]

                    confirm = st.checkbox(
                        "I confirm that I want to delete this sale."
                    )

                    if st.button(
                        "Delete Sale",
                        type="primary"
                    ):

                        if not confirm:
                            st.warning(
                                "Please confirm before deleting."
                            )

                        else:

                            delete_connection = None
                            delete_cursor = None

                            try:
                                delete_connection = get_connection()

                                if delete_connection is None:
                                    st.error(
                                        "Database connection failed!"
                                    )

                                else:

                                    delete_cursor = (
                                        delete_connection.cursor()
                                    )

                                    # Lock selected manual sale.

                                    delete_cursor.execute(
                                        """
                                        SELECT quantity, product_id
                                        FROM sales
                                        WHERE sale_id = %s
                                        AND source_key IS NULL
                                        FOR UPDATE
                                        """,
                                        (selected_sale["sale_id"],)
                                    )

                                    sale = delete_cursor.fetchone()

                                    if sale is None:

                                        delete_connection.rollback()
                                        st.error("Sale not found.")

                                    else:

                                        delete_cursor.execute(
                                            """
                                            DELETE FROM sales
                                            WHERE sale_id = %s
                                            AND source_key IS NULL
                                            """,
                                            (selected_sale["sale_id"],)
                                        )

                                        if delete_cursor.rowcount == 1:

                                            delete_cursor.execute(
                                                """
                                                UPDATE products
                                                SET stock_quantity =
                                                    stock_quantity + %s
                                                WHERE product_id = %s
                                                """,
                                                (
                                                    sale[0],
                                                    sale[1]
                                                )
                                            )

                                            if delete_cursor.rowcount != 1:
                                                raise Exception(
                                                    "Product stock could not be restored."
                                                )

                                            delete_connection.commit()

                                            st.success(
                                                "Sale deleted and stock "
                                                "restored successfully!"
                                            )

                                            st.rerun()

                                        else:

                                            delete_connection.rollback()
                                            st.error(
                                                "Sale could not be deleted."
                                            )

                            except Exception as e:

                                if delete_connection:
                                    delete_connection.rollback()

                                st.error(
                                    f"Delete failed: {e}"
                                )

                            finally:

                                if delete_cursor:
                                    delete_cursor.close()

                                if delete_connection:
                                    delete_connection.close()

                else:
                    st.info(
                        "No manually added sales available for deletion."
                    )

        except Exception as e:

            if connection:
                connection.rollback()

            st.error(f"Unable to load sales: {e}")

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()
