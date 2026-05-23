-- =====================================================
-- QUESTION 1
-- 10 most expensive products
-- =====================================================

SELECT
    PRODUCT_COD,
    PRODUCT_NAME,
    PRODUCT_VAL
FROM data_product
ORDER BY PRODUCT_VAL DESC
LIMIT 10;


-- =====================================================
-- QUESTION 2
-- Sections from BEBIDAS and PADARIA departments
-- =====================================================

SELECT DISTINCT
    DEP_NAME,
    SECTION_NAME
FROM data_product
WHERE DEP_NAME IN ('BEBIDAS', 'PADARIA')
ORDER BY DEP_NAME, SECTION_NAME;


-- =====================================================
-- QUESTION 3
-- Total sales by business area during Q1 2019
-- =====================================================

SELECT
    sc.BUSINESS_NAME,
    SUM(ps.SALES_VALUE) AS total_sales
FROM data_product_sales ps
INNER JOIN data_store_cad sc
    ON ps.STORE_CODE = sc.STORE_CODE
WHERE ps.DATE BETWEEN '2019-01-01' AND '2019-03-31'
GROUP BY sc.BUSINESS_NAME
ORDER BY total_sales DESC;