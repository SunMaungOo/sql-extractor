from extract import get_last_sql_token,is_procedure_end_token,extract_procedure_code,extract_view

def test_get_last_sql_token():
    sql = """

    """

    token = get_last_sql_token(sql=sql)

    assert(token is None)

def test_get_last_sql_token2():
    sql = """

    SELECT * 
    FROM foo;

    """

    token = get_last_sql_token(sql=sql)

    assert(str(token)==";")

def test_is_procedure_end_token():

    sql = """
    CREATE PROCEDURE dbo.foo AS 
    BEGIN
    SELECT * 
    FROM foo;
    

    """

    token = get_last_sql_token(sql=sql)

    assert(not is_procedure_end_token(token))

def test_is_procedure_end_token2():

    sql = """


    CREATE PROCEDURE dbo.foo
    AS
    BEGIN
        IF @a = 10
        BEGIN
            SET @a = 20
        END
    END

    """

    token = get_last_sql_token(sql=sql)

    assert(is_procedure_end_token(token))

def test_is_procedure_end_token3():

    sql = """


    CREATE PROCEDURE dbo.foo
    AS
    BEGIN
        IF @a = 10
        BEGIN
            SET @a = 20
        END
    GO

    """

    token = get_last_sql_token(sql=sql)

    assert(is_procedure_end_token(token))

def test_extract_procedure_code():
    
    sql = """
    CREATE PROC [dbo].[Test] @date_time [DATE] AS
    DECLARE @age int = 10;
    END
    """

    expected = """DECLARE @age int = 10;"""

    extracted = extract_procedure_code(sql).strip()

    assert(extracted==expected)

def test_extract_procedure_code2():
    
    sql = """
    CREATE PROC [dbo].[Test] @date_time [DATE] AS
    BEGIN
     DECLARE @age int = 10;
    END
    """

    expected = """DECLARE @age int = 10;"""

    extracted = extract_procedure_code(sql).strip()

    assert(extracted==expected)

def test_extract_procedure_code3():
    
    sql = """
    CREATE PROC [dbo].[Test] @date_time [DATE] AS
     DECLARE @age int = 10;
    END
    """

    expected = """DECLARE @age int = 10;"""

    extracted = extract_procedure_code(sql).strip()

    assert(extracted==expected)

def test_extract_procedure_code4():
    
    sql = """
    CREATE PROC [dbo].[Test] @date_time [DATE] AS
     DECLARE @age int = 10;
    """

    expected = """DECLARE @age int = 10;"""

    extracted = extract_procedure_code(sql).strip()

    assert(extracted==expected)

def test_extract_view():
    sql = """
    CREATE VIEW [dbo].[Test] AS 
    SELECT * FROM foo
    """


    expected = """SELECT * FROM foo"""

    extracted = extract_view(sql).strip()

    assert(extracted==expected)

def test_extract_view2():
    sql = """
    CREATE VIEW [dbo].[Test] AS 
    (
    SELECT * FROM foo
    )
    """


    expected = """SELECT * FROM foo"""

    extracted = extract_view(sql).strip()

    assert(extracted==expected) 


def test_main():

    test_get_last_sql_token()
    test_get_last_sql_token2()
    test_is_procedure_end_token()
    test_is_procedure_end_token2()
    test_is_procedure_end_token3()
    test_extract_procedure_code()
    test_extract_procedure_code2()
    test_extract_procedure_code3()
    test_extract_procedure_code4()
    test_extract_view()
    test_extract_view2()
    

if __name__=="__main__":
    test_main()