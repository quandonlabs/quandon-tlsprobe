import ssl

def test_python_supports_tls13():
    assert ssl.HAS_TLSv1_3, 'This python cannot negotiate TLS 1.3'

def test_default_context_rejects_weak_versions():
    ctx = ssl.create_default_context()
    assert ctx.minimum_version >= ssl.TLSVersion.TLSv1_2
    
def test_package_importable():
    import quandon_tlsprobe as m
    assert m.__version__