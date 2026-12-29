def test_smoke():
    import ecommerce_analytics_system.cli 
    assert hasattr(ecommerce_analytics_system.cli.main, "main")