
import streamlit as st
import pandas as pd
from core.db_connection import get_connection


def import_products():

    st.title("📦 Product Management")
    st.write("Manage your retail products and inventory.")

    tab1, tab2, tab3 = st.tabs([
        "Import Products",
        "View & Edit Products",
        "Delete Product"
    ])

    # ---------------- IMPORT PRODUCTS ----------------

    with tab1:

        st.subheader("Import Products from CSV")

        try:
            df = pd.read_csv("Retail_Sales_Dataset 2023-2025.csv")

            required_columns = ["Product", "Category", "Unit_Price"]

            if not all(col in df.columns for col in required_columns):
                st.error("CSV file is missing required columns.")
            else:

                products = df[required_columns].copy()

                products["Product"] = (
                    products["Product"].fillna("").astype(str).str.strip()
                )

                products["Category"] = (
                    products["Category"].fillna("").astype(str).str.strip()
                )

                products["Unit_Price"] = pd.to_numeric(
                    products["Unit_Price"],
                    errors="coerce"
                )

                products = products.drop_duplicates(
                    subset=["Product"],
                    keep="first"
                )

                products = products[
                    products["Product"] != ""
                ].sort_values("Product")

                invalid_products = products[
                    products["Unit_Price"].isna() |
                    (products["Unit_Price"] <= 0)
                ]

                if products.empty:
                    st.warning("No valid products found in CSV.")

                elif not invalid_products.empty:
                    st.error(
                        "Invalid or missing price found for: "
                        + ", ".join(invalid_products["Product"].tolist())
                    )

                else:

                    st.info(f"Total Products Found: {len(products)}")

                    with st.form("import_products_form"):

                        stock_values = {}

                        for _, product in products.iterrows():

                            name = product["Product"]

                            st.write(
                                f"**{name}** | {product['Category']} | "
                                f"₹{product['Unit_Price']}"
                            )

                            stock_values[name] = st.number_input(
                                f"Initial Stock - {name}",
                                min_value=0,
                                value=0,
                                step=1,
                                key=f"initial_{name}"
                            )

                        save_products = st.form_submit_button(
                            "Save Products",
                            use_container_width=True
                        )

                    if save_products:

                        connection = None
                        cursor = None

                        try:
                            connection = get_connection()

                            if connection is None:
                                st.error("Database connection failed!")

                            else:
                                cursor = connection.cursor()

                                for _, product in products.iterrows():

                                    cursor.execute(
                                        """
                                        INSERT INTO products
                                        (product_name, category, price, stock_quantity)
                                        VALUES (%s, %s, %s, %s)
                                        ON DUPLICATE KEY UPDATE
                                        category = VALUES(category),
                                        price = VALUES(price)
                                        """,
                                        (
                                            product["Product"],
                                            product["Category"],
                                            float(product["Unit_Price"]),
                                            int(stock_values[product["Product"]])
                                        )
                                    )

                                connection.commit()
                                st.success("Products saved successfully!")

                        except Exception as e:

                            if connection:
                                connection.rollback()

                            st.error(f"Import Error: {e}")

                        finally:

                            if cursor:
                                cursor.close()

                            if connection:
                                connection.close()

        except FileNotFoundError:
            st.error("CSV file not found in project folder.")

        except Exception as e:
            st.error(f"Import Error: {e}")

    # ---------------- VIEW AND EDIT PRODUCTS ----------------

    with tab2:

        st.subheader("Available Products")

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                st.error("Database connection failed!")

            else:
                cursor = connection.cursor()

                cursor.execute("""
                    SELECT product_id, product_name, category,
                           price, stock_quantity
                    FROM products
                    ORDER BY product_id
                """)

                result = cursor.fetchall()

                if result:

                    product_df = pd.DataFrame(
                        result,
                        columns=[
                            "Product ID",
                            "Product Name",
                            "Category",
                            "Price",
                            "Stock Quantity"
                        ]
                    )

                    st.dataframe(
                        product_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    st.divider()
                    st.subheader("✏️ Edit Product Details")

                    product_options = {
                        f"{row[1]} ({row[2]})": row[0]
                        for row in result
                    }

                    selected_product = st.selectbox(
                        "Select Product",
                        list(product_options.keys())
                    )

                    selected_id = product_options[selected_product]

                    selected_row = next(
                        row for row in result if row[0] == selected_id
                    )

                    with st.form("edit_product_form"):

                        category = st.text_input(
                            "Category",
                            value=selected_row[2] or ""
                        )

                        price = st.number_input(
                            "Product Price (₹)",
                            min_value=0.0,
                            value=float(selected_row[3]),
                            step=1.0
                        )

                        stock = st.number_input(
                            "Stock Quantity",
                            min_value=0,
                            value=int(selected_row[4]),
                            step=1
                        )

                        update_button = st.form_submit_button(
                            "Update Product",
                            use_container_width=True
                        )

                    if update_button:

                        if not category.strip():
                            st.warning("Category cannot be empty.")

                        elif price <= 0:
                            st.warning("Product price must be greater than zero.")

                        elif stock < 0:
                            st.warning("Stock quantity cannot be negative.")

                        else:

                            update_connection = None
                            update_cursor = None

                            try:
                                update_connection = get_connection()

                                if update_connection is None:
                                    st.error("Database connection failed!")

                                else:
                                    update_cursor = update_connection.cursor()

                                    update_cursor.execute(
                                        """
                                        UPDATE products
                                        SET category = %s,
                                            price = %s,
                                            stock_quantity = %s
                                        WHERE product_id = %s
                                        """,
                                        (
                                            category.strip(),
                                            price,
                                            stock,
                                            selected_id
                                        )
                                    )

                                    update_connection.commit()

                                    st.success("Product updated successfully!")
                                    st.rerun()

                            except Exception as e:

                                if update_connection:
                                    update_connection.rollback()

                                st.error(f"Update Error: {e}")

                            finally:

                                if update_cursor:
                                    update_cursor.close()

                                if update_connection:
                                    update_connection.close()

                else:
                    st.info("No products found. Please import products first.")

        except Exception as e:
            st.error(f"Database Error: {e}")

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    # ---------------- DELETE PRODUCT ----------------

    with tab3:

        st.subheader("🗑️ Delete Product")

        connection = None
        cursor = None

        try:
            connection = get_connection()

            if connection is None:
                st.error("Database connection failed!")

            else:
                cursor = connection.cursor()

                cursor.execute("""
                    SELECT product_id, product_name
                    FROM products
                    ORDER BY product_name
                """)

                delete_options = cursor.fetchall()

                if delete_options:

                    delete_products = {
                        row[1]: row[0] for row in delete_options
                    }

                    selected_delete = st.selectbox(
                        "Select Product to Delete",
                        list(delete_products.keys()),
                        key="delete_product_select"
                    )

                    confirm_delete = st.checkbox(
                        "I confirm that I want to delete this product."
                    )

                    if st.button(
                        "Delete Product",
                        use_container_width=True,
                        type="primary"
                    ):

                        if not confirm_delete:
                            st.warning("Please confirm before deleting.")

                        else:

                            delete_connection = None
                            delete_cursor = None

                            try:
                                delete_connection = get_connection()

                                if delete_connection is None:
                                    st.error("Database connection failed!")

                                else:
                                    delete_cursor = delete_connection.cursor()

                                    delete_cursor.execute(
                                        """
                                        DELETE FROM products
                                        WHERE product_id = %s
                                        """,
                                        (delete_products[selected_delete],)
                                    )

                                    if delete_cursor.rowcount == 0:
                                        st.warning("Product not found.")

                                    else:
                                        delete_connection.commit()

                                        st.success(
                                            "Product deleted successfully!"
                                        )

                                        st.rerun()

                            except Exception as e:

                                if delete_connection:
                                    delete_connection.rollback()

                                st.error(
                                    "Product could not be deleted. "
                                    "It may be linked to existing sales records."
                                )

                                st.caption(f"Database details: {e}")

                            finally:

                                if delete_cursor:
                                    delete_cursor.close()

                                if delete_connection:
                                    delete_connection.close()

                else:
                    st.info("No products available to delete.")

        except Exception as e:
            st.error(f"Database Error: {e}")

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()
