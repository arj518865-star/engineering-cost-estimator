
import streamlit as st
import pandas as pd
from datetime import datetime

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Engineering Cost Estimator",
    page_icon="🏗️",
    layout="wide"
)

# =====================================
# SESSION STATE
# =====================================

if "materials" not in st.session_state:
    st.session_state.materials = []

# =====================================
# FUNCTIONS
# =====================================

def calculate_cost(quantity, price):
    return quantity * price


def calculate_total(materials):
    total = 0
    for item in materials:
        total += item["Total Cost"]
    return total


def count_materials(materials):
    return len(materials)


def export_csv(materials):
    df = pd.DataFrame(materials)
    return df.to_csv(index=False).encode("utf-8")


# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("🏗️ Engineering Estimator")
st.sidebar.write("Material and Project Cost Management")

project_name = st.sidebar.text_input(
    "Project Name",
    value="My Engineering Project"
)

st.sidebar.divider()
st.sidebar.info(
    "Estimate and manage your engineering "
    "project material expenses."
)

# =====================================
# MAIN HEADER
# =====================================

st.title("🏗️ Engineering Material & Project Cost Estimator")

st.write(f"### Project: {project_name}")

st.caption(
    "A Python and Streamlit Engineering Mini-System"
)

# =====================================
# NAVIGATION
# =====================================

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Dashboard",
    "➕ Add Materials",
    "📋 Records",
    "ℹ️ About"
])

# =====================================
# TAB 1: DASHBOARD
# =====================================

with tab1:

    st.subheader("Project Overview")

    total = calculate_total(st.session_state.materials)
    count = count_materials(st.session_state.materials)

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Project Cost",
        f"₱{total:,.2f}"
    )

    col2.metric(
        "Total Materials",
        count
    )

    st.divider()

    st.subheader("Material Cost Analysis")

    if st.session_state.materials:

        df = pd.DataFrame(st.session_state.materials)

        st.bar_chart(
            df,
            x="Material",
            y="Total Cost"
        )

        st.subheader("Material Summary")

        st.dataframe(
            df,
            use_container_width=True
        )

    else:
        st.info("No materials added yet.")

# =====================================
# TAB 2: ADD MATERIALS
# =====================================

with tab2:

    st.subheader("Add Project Materials")

    with st.form("material_form"):

        name = st.text_input(
            "Material Name",
            placeholder="Example: Cement"
        )

        col1, col2 = st.columns(2)

        with col1:

            quantity = st.number_input(
                "Quantity",
                min_value=0.0,
                value=1.0,
                step=1.0
            )

            unit = st.selectbox(
                "Unit",
                [
                    "pcs",
                    "bags",
                    "kg",
                    "meters",
                    "liters",
                    "boxes",
                    "sets"
                ]
            )

        with col2:

            price = st.number_input(
                "Price per Unit (₱)",
                min_value=0.0,
                value=0.0,
                step=10.0
            )

        submitted = st.form_submit_button(
            "Calculate and Add Material",
            use_container_width=True
        )

        if submitted:

            if not name.strip():
                st.error("Please enter a material name.")

            elif quantity <= 0:
                st.error("Quantity must be greater than zero.")

            elif price <= 0:
                st.error("Price must be greater than zero.")

            else:

                total_cost = calculate_cost(
                    quantity,
                    price
                )

                material = {
                    "Material": name.strip(),
                    "Quantity": quantity,
                    "Unit": unit,
                    "Unit Price": price,
                    "Total Cost": total_cost,
                    "Date Added": datetime.now().strftime(
                        "%Y-%m-%d %H:%M"
                    )
                }

                st.session_state.materials.append(material)

                st.success(
                    f"{name} added successfully!"
                )

                st.rerun()

# =====================================
# TAB 3: RECORDS
# =====================================

with tab3:

    st.subheader("Material Records")

    if st.session_state.materials:

        df = pd.DataFrame(st.session_state.materials)

        st.dataframe(
            df,
            use_container_width=True
        )

        st.divider()

        st.subheader("Download Bill of Materials")

        csv = export_csv(st.session_state.materials)

        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name="engineering_bill_of_materials.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.divider()

        st.subheader("Delete Records")

        selected = st.selectbox(
            "Select material to delete",
            range(len(st.session_state.materials)),
            format_func=lambda i: st.session_state.materials[i]["Material"]
        )

        if st.button("Delete Selected Material"):

            deleted = st.session_state.materials.pop(selected)

            st.success(
                f"{deleted['Material']} deleted."
            )

            st.rerun()

        if st.button("Clear All Records"):

            st.session_state.materials = []

            st.success("All records cleared.")

            st.rerun()

    else:

        st.info("No material records available.")

# =====================================
# TAB 4: ABOUT
# =====================================

with tab4:

    st.subheader("About This System")

    st.write("""
    The Engineering Material and Project Cost Estimator
    is a Python-based application designed to estimate
    material expenses for engineering and construction
    projects.

    The system helps users calculate material costs,
    manage records, analyze expenses, and download
    a Bill of Materials.
    """)

    st.subheader("System Features")

    st.markdown("""
    - Automatic material cost calculation
    - Quantity and unit price input
    - Project cost dashboard
    - Material records management
    - Cost analysis chart
    - CSV Bill of Materials export
    """)

    st.subheader("Developed By")

    st.write("Group Members:")

    st.write("""
    1. Member 1
    2. Member 2
    3. Member 3
    """)

    st.write("Course: BES 212 – Computer Fundamentals and Programming")

# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "Engineering Material & Project Cost Estimator | "
    "Developed with Python and Streamlit"
      )
  
