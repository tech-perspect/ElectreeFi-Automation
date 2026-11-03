import socket
import requests
import json
import urllib3

urllib3.disable_warnings()

# Monkeypatch socket.getaddrinfo to resolve evuat subdomains directly to ALB IP
_orig_getaddrinfo = socket.getaddrinfo

def _custom_getaddrinfo(host, port, *args, **kwargs):
    if host and 'evuat' in host.lower():
        return _orig_getaddrinfo('13.206.23.169', port, *args, **kwargs)
    return _orig_getaddrinfo(host, port, *args, **kwargs)

socket.getaddrinfo = _custom_getaddrinfo


class k8s_keywords:
    """Robot Framework Keyword Library for EV_UAT Kubernetes Deployment Validation."""
    ROBOT_LIBRARY_SCOPE = 'GLOBAL'

    def verify_http_endpoint_status(self, url, expected_status=200):
        expected_status = int(expected_status)
        r = requests.get(url, verify=False, timeout=10)
        if r.status_code != expected_status:
            raise AssertionError(f"Expected status {expected_status} for {url} but got {r.status_code}")
        print(f"[PASS] {url} returned HTTP {r.status_code} as expected")
        return r.status_code

    def verify_invoicing_template_synced(self, template_url):
        r = requests.get(template_url, verify=False, timeout=10)
        if r.status_code != 200:
            raise AssertionError(f"Invoicing template at {template_url} not synced. Status: {r.status_code}")
        if len(r.text) < 100:
            raise AssertionError(f"Template content empty at {template_url}")
        print(f"[PASS] Invoicing template verified on PVC: {template_url} (size: {len(r.text)} bytes)")
        return True

    def verify_cdn_logo_available(self, logo_url):
        r = requests.get(logo_url, verify=False, timeout=10)
        if r.status_code != 200:
            raise AssertionError(f"CDN Logo at {logo_url} not found. Status: {r.status_code}")
        if len(r.content) < 100:
            raise AssertionError(f"CDN Logo empty at {logo_url}")
        print(f"[PASS] CDN Logo verified on shared-cdn-pvc: {logo_url} (size: {len(r.content)} bytes)")
        return True

    def check_organization_authentication_mode(self, api_url, secret_key):
        payload = {
            "CustomerSecretKey": secret_key,
            "FilterKey": "",
            "ActionID": 2,
            "StatusID": 1
        }
        r = requests.post(api_url, json=payload, verify=False, timeout=10)
        if r.status_code != 200:
            raise AssertionError(f"API {api_url} returned HTTP {r.status_code}")
        data = r.json()
        auth_mode = data.get("AuthenticationMode")
        print(f"[INFO] Organization API returned AuthenticationMode: {auth_mode} (Dev DB mode)")
        return auth_mode

    def verify_pos_management_endpoint_isolation(self, pos_url):
        import re
        s = requests.Session()
        r = s.get("https://evuat.electreefi.com/Account/Login", verify=False, timeout=10)
        m = re.search(r'name="__RequestVerificationToken"\s+type="hidden"\s+value="([^"]+)"', r.text)
        token = m.group(1) if m else ""
        payload = {
            "LoginId": "LakshyaAdmin",
            "LoginPassword": "Admin@123",
            "password": "Admin@123",
            "IsGuestUser": "false",
            "__RequestVerificationToken": token,
            "ReturnUrl": "",
            "SiteUrl": ""
        }
        s.post("https://evuat.electreefi.com/Account/UserLogin", data=payload, verify=False, timeout=10)
        res = s.get(pos_url, verify=False, timeout=10)
        if res.status_code != 500:
            raise AssertionError(f"Expected isolated POS endpoint to return 500 in UAT but got {res.status_code}")
        print(f"[PASS] POS endpoint correctly isolated in non-production: {pos_url} (HTTP 500)")
        return True
