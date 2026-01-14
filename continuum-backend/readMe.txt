--------------------------------
Venv (Virtual Environment) Setup
--------------------------------

// Building a venv
// ---------------

// After cloning the repo, run the following command:
python -m venv .venv

// to activate venv:
.venv/Scripts/activate

// loading dependencies into venv
pip install -r requirements.txt

// Done!

// to save venv dependencies:
// ONLY RUN IF NEW DEPENDENCIES ARE INSTALLED
// TELL YOUR FRIENDS IF THEY NEED TO INSTALL THESE
pip freeze > requirements.txt

--------------------
Loading Node Modules
--------------------
//load node_modules
npm install

--------------
Database Setup
--------------

// Initialization
// --------------

// Setup for local dev database
// 1. Download PostgreSQL 18.1 (https://www.enterprisedb.com/downloads/postgres-postgresql-downloads)
// 2. Use 'admin' as your superuser password
// 3. Use 5432 as your port #
// 4. Save wherever you want locally
// 5. Install (Make sure you install PgAdmin!)
// 6. Once install is complete, open PgAdmin
// 7. Click "Add New Server"
// 8. Name: Anything you want, this is just the name of the server group in PgAdmin
// 9. Enter the following parameters in the connection tab:
//    Hostname: 'localhost'
//    Port: '5432'
//    Maintenance Database: 'postgres'
//    Username: 'postgres'
//    Password: 'admin'
//    Leave everything else blank
// 10. To populate database with all Continuum tables, constraints and data, run
//     the scripts in the dbScripts folder in the following order:
//      - (If tables are already present) dbReset.sql
//      - create_tables.sql
//      - run py manage.py migrate in CLI
//      - run load_data.py via the CLI, using the following command:
//        py dbScripts/load_data.py

// Resetting to Fresh Data
// -----------------------

// Run the scripts in the dbScripts folder in the following order:
//      - dbReset.sql
//      - create_tables.sql
//      - run py manage.py migrate in CLI
//      - run py dbScripts/load_data.py in CLI
//