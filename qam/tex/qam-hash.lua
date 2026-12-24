-- qam-hash.lua -- SHA-512 for qam.sty under LuaLaTeX (option hash=sha512)
--
-- pdfTeX has only MD5 (\pdf@mdfivesum); LuaTeX ships sha2.digest512.  Hashes are upper-case hex, as in
-- qam/tools/qamhash.py, over the UTF-8 bytes of the canonical line.  License: CC BY 4.0
qam_hash = qam_hash or {}

local function hex(bytes)
  return (bytes:gsub(".", function(c) return string.format("%02X", c:byte()) end))
end

function qam_hash.sha512(text)
  tex.sprint(-2, hex(sha2.digest512(text)))
end

function qam_hash.file_sha512(name)
  local path = kpse.find_file(name) or name
  local f = io.open(path, "rb")
  if not f then
    tex.sprint(-2, "MISSING")
    return
  end
  local data = f:read("*a")
  f:close()
  tex.sprint(-2, hex(sha2.digest512(data)))
end
