"""Tạo tài liệu Lark có BẢNG (docx descendant API) – dùng chung.
from lark_bang import lark, doc_moi, them_khoi, chu, tieu_de, bang"""
import json, urllib.request, itertools
_id = itertools.count(1)
def lark(m, p, b=None):
    r = urllib.request.Request("https://ndg-sync.ndg-ai.workers.dev/lark/api",
        data=json.dumps({"method": m, "path": p, "body": b}).encode(),
        headers={"content-type": "application/json", "user-agent": "curl/8.5.0"})
    return json.loads(urllib.request.urlopen(r).read())
def _txt(s, bold=False, bt=2, key="text"):
    st = {"bold": True} if bold else {}
    return {"block_type": bt, key: {"elements": [{"text_run": {"content": str(s), "text_element_style": st}}]}}
def chu(s, bold=False): return [_txt(s, bold)]
def tieu_de(s): return [_txt(s, bt=4, key="heading2")]
def gach(s): return [_txt(s, bt=12, key="bullet")]
def bang(hang, cot_rong=None):
    """hang: list các dòng (dòng 0 = tiêu đề). Trả về (block gốc, danh sách descendants)."""
    R, C = len(hang), len(hang[0]); tid = f"t{next(_id)}"; cells = []; desc = []
    for i, row in enumerate(hang):
        for v in row:
            cid, xid = f"c{next(_id)}", f"x{next(_id)}"
            cells.append(cid)
            desc.append({"block_id": cid, "block_type": 32, "table_cell": {}, "children": [xid]})
            b = _txt(v, bold=(i == 0)); b["block_id"] = xid; b["children"] = []; desc.append(b)
    prop = {"row_size": R, "column_size": C, "header_row": True}
    if cot_rong: prop["column_width"] = cot_rong
    t = {"block_id": tid, "block_type": 31, "table": {"property": prop}, "children": cells}
    return tid, [t] + desc
def doc_moi(title):
    return lark("POST", "/open-apis/docx/v1/documents", {"title": title})["data"]["document"]["document_id"]
def them_khoi(doc, khoi):
    """khoi: list block thường hoặc tuple (tid, desc) của bang()."""
    for k in khoi:
        if isinstance(k, tuple):
            tid, desc = k
            r = lark("POST", f"/open-apis/docx/v1/documents/{doc}/blocks/{doc}/descendant",
                     {"children_id": [tid], "descendants": desc, "index": -1})
        else:
            r = lark("POST", f"/open-apis/docx/v1/documents/{doc}/blocks/{doc}/children", {"children": [k], "index": -1})
        if r.get("code") != 0: print("LOI", r.get("code"), r.get("msg"), json.dumps(r)[:300]); return False
    return True
def chuyen_chu(doc):
    return lark("POST", f"/open-apis/drive/v1/permissions/{doc}/members/transfer_owner?type=docx",
                {"member_type": "openid", "member_id": "CHU_SHOP"})
