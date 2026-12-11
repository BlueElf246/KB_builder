---
topic: databricks-docs
sources: [dbxdoc-constraints-on-databricks#s0-s10]
updated: 2026-11-30
---

# Constraints on Databricks

Trang tài liệu chính thức Databricks (AWS): Delta Lake tables on Databricks support enforced constraints (`NOT NULL`, `CHECK`) that reject invalid data, and informational primary key, foreign key, and unique constraints for query optimization. Bài giữ nguyên nội dung gốc (tiếng Anh) của 11 mục, gồm 5 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Data quality và rule validate cho Silver/Gold" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-constraints-on-databricks#s0]

Databricks supports standard SQL constraint management clauses:

- Enforced constraints verify data integrity before adding rows to a table.
- Informational constraints (primary key, foreign key, and unique constraints) define relationships between fields in tables and aren't enforced.

All constraints on Databricks require Delta Lake.

For a related concept in Lakeflow pipelines, see [Manage data quality with pipeline expectations](https://docs.databricks.com/aws/en/ldp/expectations).

## Enforced constraints   ^[dbxdoc-constraints-on-databricks#s1]

When a constraint is violated, the transaction fails with an error. Databricks supports two types of constraints:

- `NOT NULL`: indicates that values in specific columns cannot be null.
- `CHECK`: indicates that a specified boolean expression must be true for each input row.

> [!note]
> Adding a constraint upgrades the table writer protocol if the current writer version is less than 3. This might affect compatibility with external Delta Lake clients. See [Delta Lake feature compatibility and protocols](https://docs.databricks.com/aws/en/tables/features/feature-compatibility).

### NOT NULL constraint   ^[dbxdoc-constraints-on-databricks#s2]

When you create a table, specify `NOT NULL` constraints in the schema. To drop or add `NOT NULL` constraints after creation, use the `ALTER TABLE ... ALTER COLUMN` command. The following example creates a `people_demo` table that the rest of this section reuses:

```sql
CREATE OR REPLACE TABLE main.default.people_demo (
  id INT NOT NULL,
  firstName STRING,
  middleName STRING NOT NULL,
  lastName STRING,
  gender STRING,
  birthDate TIMESTAMP,
  ssn STRING,
  salary INT
);

ALTER TABLE main.default.people_demo ALTER COLUMN middleName DROP NOT NULL;
ALTER TABLE main.default.people_demo ALTER COLUMN ssn SET NOT NULL;
```

Databricks verifies that all existing rows satisfy the constraint before adding a `NOT NULL` constraint to a table.

If you specify a `NOT NULL` constraint on a column nested within a struct, the parent struct must also be not null. Columns nested within array or map types don't accept `NOT NULL` constraints.

See [CREATE TABLE \[USING\]](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-table-using) and [ALTER TABLE ALTER COLUMN](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-alter-table).

### CHECK constraint   ^[dbxdoc-constraints-on-databricks#s3]

Manage `CHECK` constraints with the `ALTER TABLE ADD CONSTRAINT` and `ALTER TABLE DROP CONSTRAINT` commands. `ALTER TABLE ADD CONSTRAINT` verifies that all existing rows satisfy the constraint before adding the constraint to the table.

The following restrictions apply to check constraints:

- A `CHECK` constraint expression can use any SQL functions in Spark that always return the same result when given the same argument values, except the following types of functions:
	- User-defined functions.
	- Aggregate functions.
	- Window functions.
	- Functions returning multiple rows.

#### Add to an existing table   ^[dbxdoc-constraints-on-databricks#s4]

The following example adds a `CHECK` constraint to the `people_demo` table created in the previous section, then drops it:

```sql
ALTER TABLE main.default.people_demo ADD CONSTRAINT dateWithinRange CHECK (birthDate > '1900-01-01');
ALTER TABLE main.default.people_demo DROP CONSTRAINT dateWithinRange;
```

See [ALTER TABLE ADD CONSTRAINT](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-alter-table#add-constraint) and [ALTER TABLE DROP CONSTRAINT](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-alter-table#drop-constraint).

#### View check constraint table properties   ^[dbxdoc-constraints-on-databricks#s5]

Use the `DESCRIBE DETAIL` and `SHOW TBLPROPERTIES` commands to see a table's `CHECK` constraints. The following example adds a constraint to `people_demo`, then displays it:

```sql
ALTER TABLE main.default.people_demo ADD CONSTRAINT validIds CHECK (id > 1 and id < 99999999);

DESCRIBE DETAIL main.default.people_demo;

SHOW TBLPROPERTIES main.default.people_demo;
```

#### Remove check constraints   ^[dbxdoc-constraints-on-databricks#s6]

In Databricks Runtime 15.4 LTS and above, use the `DROP FEATURE` command to remove check constraints from a table and downgrade the table protocol.

See [Drop a Delta Lake table feature and downgrade table protocol](https://docs.databricks.com/aws/en/tables/features/drop-feature).

## Declare primary key, foreign key, and unique constraints   ^[dbxdoc-constraints-on-databricks#s7]

Primary key, foreign key, and unique constraints are informational only and aren't enforced. They might improve performance through [query optimizations](https://docs.databricks.com/aws/en/sql/user/queries/query-optimization-constraints).

- **Primary key and foreign key**: available for Unity Catalog and Delta Lake tables in Databricks Runtime 13.3 LTS and above. GA in Databricks Runtime 15.2 and above. Foreign keys must reference a primary key or unique constraint in another table.
- **Unique**: available in Public Preview for Unity Catalog and Delta Lake tables in Databricks SQL and Databricks Runtime 18.2 and above. A table can have multiple unique constraints. Foreign keys can reference a unique column using `REFERENCES parent_table(unique_col)`. Unique columns can be nullable because `NULL` values are treated as distinct from each other.

Query the `information_schema`, use `DESCRIBE TABLE EXTENDED`, or use `SHOW CREATE TABLE` to get details about how constraints are applied across a given catalog.

### Add to new tables   ^[dbxdoc-constraints-on-databricks#s8]

Declare primary keys, foreign keys, and unique constraints as part of the table specification clause during table creation:

```sql
CREATE OR REPLACE TABLE main.default.T(pk1 INTEGER NOT NULL, pk2 INTEGER NOT NULL,
                CONSTRAINT t_pk PRIMARY KEY(pk1, pk2));
-- fk1 maps to T.pk1 and fk2 maps to T.pk2, by position in T's primary key.
CREATE OR REPLACE TABLE main.default.S(pk INTEGER NOT NULL PRIMARY KEY,
                fk1 INTEGER, fk2 INTEGER,
                CONSTRAINT s_t_fk FOREIGN KEY(fk1, fk2) REFERENCES main.default.T);
CREATE OR REPLACE TABLE main.default.U(id INTEGER NOT NULL, email STRING NOT NULL,
                CONSTRAINT u_uq_email UNIQUE(email));
```

CTAS statements don't support this constraint clause.

A foreign key maps its columns to the parent key's columns by position. In the example, the foreign key `s_t_fk` on table `S` maps `fk1` to `pk1` and `fk2` to `pk2` in table `T`. Because the `REFERENCES` clause doesn't list parent columns, the columns map in the order of the parent table's `PRIMARY KEY` definition. To list the parent columns explicitly, write them after the table name, such as `REFERENCES main.default.T(pk1, pk2)`.

When you declare a foreign key, the following rules apply:

- Foreign key column names and constraint names don't need to match the names in the parent table.
- The number of foreign key columns must match the number of parent key columns.
- The data type of each foreign key column must match the data type of its parent column.

See [CONSTRAINT clause](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-table-constraint).

### Add to existing tables   ^[dbxdoc-constraints-on-databricks#s9]

Alternatively, add the same constraints to tables that already exist. This approach reaches the same result as the previous section. The following example recreates `T`, `S`, and `U` without constraints, then adds each constraint with `ALTER TABLE ADD CONSTRAINT`. Add a primary key before the foreign key that references it:

```sql
CREATE OR REPLACE TABLE main.default.T(pk1 INTEGER NOT NULL, pk2 INTEGER NOT NULL);
CREATE OR REPLACE TABLE main.default.S(pk INTEGER NOT NULL, fk1 INTEGER, fk2 INTEGER);
CREATE OR REPLACE TABLE main.default.U(id INTEGER NOT NULL, email STRING NOT NULL);

ALTER TABLE main.default.T ADD CONSTRAINT t_pk PRIMARY KEY(pk1, pk2);
ALTER TABLE main.default.S ADD CONSTRAINT s_t_fk FOREIGN KEY(fk1, fk2) REFERENCES main.default.T;
ALTER TABLE main.default.U ADD CONSTRAINT u_uq_email UNIQUE(email);
```

## Additional resources   ^[dbxdoc-constraints-on-databricks#s10]

- [ALTER TABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-alter-table)
- [ADD CONSTRAINT](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-alter-table-add-constraint)
- [DROP CONSTRAINT](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-alter-table-drop-constraint)
- [CONSTRAINT clause](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-table-constraint)
- [Relationships between metric views](https://docs.databricks.com/aws/en/uc-semantics/metric-views/relationships)

## Liên kết
- [[#Enforced constraints]] **DETAILS** → [[#NOT NULL constraint]] — mục con *NOT NULL constraint*
- [[#Enforced constraints]] **DETAILS** → [[#CHECK constraint]] — mục con *CHECK constraint*
- [[#CHECK constraint]] **DETAILS** → [[#Add to an existing table]] — mục con *Add to an existing table*
- [[#CHECK constraint]] **DETAILS** → [[#View check constraint table properties]] — mục con *View check constraint table properties*
- [[#CHECK constraint]] **DETAILS** → [[#Remove check constraints]] — mục con *Remove check constraints*
- [[#Declare primary key, foreign key, and unique constraints]] **DETAILS** → [[#Add to new tables]] — mục con *Add to new tables*
- [[#Declare primary key, foreign key, and unique constraints]] **DETAILS** → [[#Add to existing tables]] — mục con *Add to existing tables*

## Liên quan
- [[dbx-manage-data-quality-with-pipeline-expectations]] — trang gốc có link tới trang *Manage data quality with pipeline expectations*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-constraints-on-databricks]] (silver) — https://docs.databricks.com/aws/en/tables/constraints
