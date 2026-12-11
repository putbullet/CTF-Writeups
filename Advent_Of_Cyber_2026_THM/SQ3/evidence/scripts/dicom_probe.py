import socket
import struct
import sys

HOST = "10.128.153.203"
PORT = 11112

def build_item(item_type: int, payload: bytes) -> bytes:
    return struct.pack(">BBH", item_type, 0, len(payload)) + payload

def build_associate_rq(called_aet: str, calling_aet: str = "ECHOSCU") -> bytes:
    called = called_aet.encode("ascii")[:16].ljust(16, b" ")
    calling = calling_aet.encode("ascii")[:16].ljust(16, b" ")

    app_ctx = build_item(0x10, b"1.2.840.10008.3.1.1.1")
    abs_syn = build_item(0x30, b"1.2.840.10008.1.1")      # Verification SOP Class
    xfer_syn = build_item(0x40, b"1.2.840.10008.1.2")     # Implicit VR Little Endian
    pres_ctx_body = struct.pack(">BBBB", 1, 0, 0, 0) + abs_syn + xfer_syn
    pres_ctx = build_item(0x20, pres_ctx_body)

    max_len = build_item(0x51, struct.pack(">I", 16384))
    impl_uid = build_item(0x52, b"1.2.826.0.1.3680043.9.3811.2.0.1")
    impl_ver = build_item(0x55, b"PYPROBE_1.0")
    user_info = build_item(0x50, max_len + impl_uid + impl_ver)

    var_items = app_ctx + pres_ctx + user_info
    body = struct.pack(">HH", 1, 0) + called + calling + (b"\x00" * 32) + var_items
    return struct.pack(">BB I", 0x01, 0x00, len(body)) + body

def parse_pdu(data: bytes) -> dict:
    if len(data) < 6:
        return {"raw": data, "error": "short PDU"}
    pdu_type, _, pdu_len = struct.unpack(">BBI", data[:6])
    payload = data[6:6+pdu_len]
    info = {"pdu_type": pdu_type, "pdu_len": pdu_len, "raw_hex": data.hex()}
    if pdu_type == 0x02:
        info["type_name"] = "A-ASSOCIATE-AC"
        if len(payload) >= 68:
            info["called_aet"] = payload[4:20].decode("ascii", "replace").strip()
            info["calling_aet"] = payload[20:36].decode("ascii", "replace").strip()
            # parse variable items
            pos = 68
            items = []
            while pos + 4 <= len(payload):
                it, _, il = struct.unpack(">BBH", payload[pos:pos+4])
                iv = payload[pos+4:pos+4+il]
                items.append((hex(it), iv))
                pos += 4 + il
            info["items"] = items
    elif pdu_type == 0x03:
        info["type_name"] = "A-ASSOCIATE-RJ"
        if len(payload) >= 4:
            info["result"] = payload[1]
            info["source"] = payload[2]
            info["reason"] = payload[3]
    elif pdu_type == 0x07:
        info["type_name"] = "A-ABORT"
        if len(payload) >= 4:
            info["source"] = payload[2]
            info["reason"] = payload[3]
    else:
        info["type_name"] = f"UNKNOWN_{pdu_type:#x}"
    return info

def probe_aet(called_aet: str, calling_aet: str = "ECHOSCU", timeout: float = 3.0) -> dict:
    pdu = build_associate_rq(called_aet, calling_aet)
    with socket.create_connection((HOST, PORT), timeout=timeout) as s:
        s.settimeout(timeout)
        s.sendall(pdu)
        hdr = s.recv(6)
        if len(hdr) < 6:
            return {"called": called_aet, "raw": hdr, "error": "short header"}
        _, _, plen = struct.unpack(">BBI", hdr)
        rest = b""
        while len(rest) < plen:
            chunk = s.recv(plen - len(rest))
            if not chunk:
                break
            rest += chunk
        res = parse_pdu(hdr + rest)
        res["called"] = called_aet
        res["calling"] = calling_aet
        return res

if __name__ == "__main__":
    aets = sys.argv[1:] or ["ANY-SCP", "CYPHERCREEK", "CYPHER_CREEK", "CYPHERCREEK_CLINIC", "DOCWILL", "DRWILL"]
    for aet in aets:
        try:
            r = probe_aet(aet)
            print(f"{aet:22s} -> {r.get('type_name')} { {k:v for k,v in r.items() if k not in ('raw_hex','type_name','called','calling')} }")
        except Exception as e:
            print(f"{aet:22s} -> ERR: {e}")
