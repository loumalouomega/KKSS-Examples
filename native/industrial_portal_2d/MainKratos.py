# Kratos applications this case needs; checked before anything is read or written.
import importlib.util as _kkss_find
import sys as _kkss_sys

_KKSS_REQUIRED_APPLICATIONS = ["StructuralMechanicsApplication"]


def _kkss_missing_applications():
    if _kkss_find.find_spec("KratosMultiphysics") is None:
        return ["KratosMultiphysics"]
    missing = []
    for name in _KKSS_REQUIRED_APPLICATIONS:
        try:
            found = _kkss_find.find_spec("KratosMultiphysics." + name) is not None
        except (ImportError, ValueError):
            found = False
        if not found:
            missing.append(name)
    return missing


_kkss_missing = _kkss_missing_applications()
if _kkss_missing:
    print("Missing Kratos applications: " + ", ".join(_kkss_missing), file=_kkss_sys.stderr)
    print("Install them (pip install Kratos<Name>, e.g. KratosFluidDynamicsApplication) or point kratos.installPath at a build that has them.", file=_kkss_sys.stderr)
    _kkss_sys.exit(3)

import sys
import os
import time
import importlib
import json
import os
import math

import KratosMultiphysics

def StopRequested():
    # Cooperative stop: the launcher names a file (KRATOS_PREVIEW_STOP_FILE) and
    # the run it addresses (KRATOS_PREVIEW_RUN_ID). Only a file holding THIS
    # run's id counts, so a leftover from an earlier run cannot stop this one.
    # Standalone launches set neither variable and this is a no-op.
    stop_file = os.environ.get("KRATOS_PREVIEW_STOP_FILE")
    run_id = os.environ.get("KRATOS_PREVIEW_RUN_ID")
    if not stop_file or not run_id:
        return False
    try:
        with open(stop_file, "r") as handle:
            return handle.read().strip() == run_id
    except OSError:
        return False

def KkssReadJsonFile(path):
    import json as _json
    try:
        with open(path, "r") as handle:
            value = _json.load(handle)
    except (OSError, ValueError):
        return None
    return value if isinstance(value, dict) else None


def KkssWriteJsonFile(path, record):
    import json as _json
    import os as _os
    tmp = "%s.%d.tmp" % (path, _os.getpid())
    try:
        with open(tmp, "w") as handle:
            _json.dump(record, handle, indent=2)
            handle.write("\n")
        _os.replace(tmp, path)
    except OSError:
        try:
            _os.remove(tmp)
        except OSError:
            pass


def KkssPidStartTicks(pid):
    try:
        with open("/proc/%d/stat" % pid, "r") as handle:
            text = handle.read()
        after = text.rsplit(")", 1)[1].split()
        ticks = int(after[19])
    except (OSError, ValueError, IndexError):
        return None
    return ticks if ticks >= 0 else None


def KkssPidAlive(pid):
    import os as _os
    try:
        _os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OSError:
        return False


def KkssStopFileFor(sidecar_path):
    if sidecar_path.endswith(".kratosrun.json"):
        return sidecar_path[: -len(".kratosrun.json")] + ".kratosstop"
    return None


def KkssScriptHonoursStop():
    try:
        with open(__file__, "r") as handle:
            return "KRATOS_PREVIEW_STOP_FILE" in handle.read()
    except OSError:
        return False


def KkssTrackClaim():
    import glob as _glob
    import os as _os
    import uuid as _uuid
    launch = _os.path.join(_os.getcwd(), ".kratoslaunch.json")
    try:
        with open(launch, "r") as handle:
            import json as _json
            claim = _json.load(handle)
        try:
            _os.remove(launch)
        except OSError:
            pass
        if isinstance(claim, dict) and isinstance(claim.get("runId"), str) and claim["runId"]:
            sidecar = claim.get("sidecar")
            if isinstance(sidecar, str) and sidecar:
                return {
                    "sidecar": sidecar,
                    "runId": claim["runId"],
                    "stopFile": claim.get("stopFile") if isinstance(claim.get("stopFile"), str) else None,
                    "stem": claim.get("stem") if isinstance(claim.get("stem"), str) else "",
                    "argv": claim.get("argv") if isinstance(claim.get("argv"), list) else None,
                    "launchedBy": "extension",
                }
    except (OSError, ValueError):
        pass
    try:
        cands = sorted(_glob.glob(_os.path.join(_os.getcwd(), "*.kratosrun.json")))
    except OSError:
        return None
    if len(cands) != 1:
        return None
    existing = KkssReadJsonFile(cands[0])
    if not existing:
        return None
    # Hands off anything that might still belong to a live run: a record that
    # reads live with a live pid — or no pid to check, the detached maybe —
    # may still be owned, including a tracked terminal run whose driver has
    # not started yet. A live record with a dead pid is a corpse to take over.
    if existing.get("status") in ("running", "starting", "detached"):
        pid = existing.get("pid")
        if not isinstance(pid, int) or KkssPidAlive(pid):
            return None
    return {
        "sidecar": cands[0],
        "runId": "manual-%s" % _uuid.uuid4().hex[:12],
        "stopFile": None,
        "stem": existing.get("stem", ""),
        "argv": None,
        "launchedBy": "manual",
    }


def KkssTrackStart():
    import os as _os
    import time as _time
    claim = KkssTrackClaim()
    if claim is None:
        return None
    prev = KkssReadJsonFile(claim["sidecar"]) or {}
    pid = _os.getpid()
    stop = claim.get("stopFile")
    if not stop and KkssScriptHonoursStop():
        stop = KkssStopFileFor(claim["sidecar"])
    record = dict(prev)
    record.update({
        "version": 1,
        "runId": claim["runId"],
        "stem": claim.get("stem") or prev.get("stem", ""),
        "status": "running",
        "launchMode": "terminal",
        "argv": claim.get("argv") or prev.get("argv") or ["python", _os.path.basename(__file__)],
        "startedAt": int(_time.time() * 1000),
        "pid": pid,
        "selfReported": True,
        "launchedBy": claim.get("launchedBy", "manual"),
    })
    ticks = KkssPidStartTicks(pid)
    if ticks is not None:
        record["pidStartTicks"] = ticks
    if stop:
        record["stopSentinel"] = stop
        # The solver loop's own check reads these from the environment; a
        # terminal inherits nothing from the launcher, so the driver exports
        # what the launch file (or the sidecar-derived default) named. A stop
        # then finalizes at the step boundary instead of only at exit.
        _os.environ["KRATOS_PREVIEW_STOP_FILE"] = stop
        _os.environ["KRATOS_PREVIEW_RUN_ID"] = claim["runId"]
    for key in ("endedAt", "exitCode", "signal", "stopRung", "stopRequested"):
        record.pop(key, None)
    record["message"] = "Running in a terminal — tracked by its own driver."
    KkssWriteJsonFile(claim["sidecar"], record)
    return {"sidecar": claim["sidecar"], "runId": claim["runId"]}


def KkssTrackExit(ctx, outcome):
    import os as _os
    import time as _time
    # outcome is None when killed from outside (KeyboardInterrupt/SystemExit):
    # no terminal record, so the run reads orphaned rather than running.
    if ctx is None or outcome is None:
        return
    status, message, exitCode = outcome
    prev = KkssReadJsonFile(ctx["sidecar"])
    if not prev or prev.get("runId") != ctx["runId"]:
        return
    cancelled = False
    stop_file = prev.get("stopSentinel")
    if isinstance(stop_file, str) and stop_file:
        try:
            with open(stop_file, "r") as handle:
                wanted = handle.read().strip()
        except OSError:
            wanted = ""
        if wanted == ctx["runId"]:
            cancelled = True
            try:
                _os.remove(stop_file)
            except OSError:
                pass
    record = dict(prev)
    if cancelled:
        record["status"] = "cancelled"
        record["stopRung"] = "sentinel"
        record["message"] = "Stop requested — finalized at the step boundary."
        record.pop("exitCode", None)
        record.pop("signal", None)
    else:
        record["status"] = status
        record["exitCode"] = exitCode
        if message is not None:
            record["message"] = message
        else:
            record.pop("message", None)
    record["endedAt"] = int(_time.time() * 1000)
    KkssWriteJsonFile(ctx["sidecar"], record)

_BEAM_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "beam-results.jsonl")
_BEAM_HEADER = json.loads("{\"version\":1,\"form\":\"LinearTimoshenkoBeamElement\",\"dimension\":2,\"sections\":[{\"name\":\"Columns\",\"design\":{\"version\":1,\"name\":\"HEB 300\",\"size\":5.5,\"materials\":[{\"name\":\"Steel\",\"E\":210000,\"nu\":0.3,\"density\":7850}],\"regions\":[{\"outline\":[[-150,-150],[150,-150],[150,-131],[5.5,-131],[5.5,131],[150,131],[150,150],[-150,150],[-150,131],[-5.5,131],[-5.5,-131],[-150,-131]],\"holes\":[],\"material\":0}]}},{\"name\":\"Rafters\",\"design\":{\"version\":1,\"name\":\"IPE 450\",\"size\":4.7,\"materials\":[{\"name\":\"Steel\",\"E\":210000,\"nu\":0.3,\"density\":7850}],\"regions\":[{\"outline\":[[-95,-225],[95,-225],[95,-210.4],[4.7,-210.4],[4.7,210.4],[95,210.4],[95,225],[-95,225],[-95,210.4],[-4.7,210.4],[-4.7,-210.4],[-95,-210.4]],\"holes\":[],\"material\":0}]}}]}")


_PORTAL = json.loads("{\"loads\":{\"G\":[[0,-999.9176984999996,0],[0,-1999.8353969999991,0],[0,-2739.3665045400003,0],[0,-1999.8353969999991,0],[0,-2739.3665045400003,0],[0,-1999.8353969999991,0],[0,-2739.3665045400003,0],[0,-1999.8353969999991,0],[0,-3103.0391185737,0],[0,-1456.115288147404,0],[0,-2352.3094077474043,0],[0,-1456.115288147404,0],[0,-2352.3094077474043,0],[0,-1456.1152881474038,0],[0,-2352.3094077474043,0],[0,-1456.115288147404,0],[0,-2352.309407747404,0],[0,-1456.115288147404,0],[0,-2352.3094077474043,0],[0,-1456.1152881474038,0],[0,-2352.3094077474043,0],[0,-1456.115288147404,0],[0,-2352.3094077474043,0],[0,-1456.115288147404,0],[0,-2831.179064147402,0],[0,-1456.115288147404,0],[0,-2352.3094077474043,0],[0,-1456.115288147404,0],[0,-2352.3094077474043,0],[0,-1456.1152881474038,0],[0,-2352.3094077474043,0],[0,-1456.115288147404,0],[0,-2352.309407747404,0],[0,-1456.115288147404,0],[0,-2352.3094077474043,0],[0,-1456.1152881474038,0],[0,-2352.3094077474043,0],[0,-1456.115288147404,0],[0,-2352.3094077474043,0],[0,-1456.115288147404,0],[0,-3103.0391185737,0],[0,-1999.8353969999991,0],[0,-2739.3665045400003,0],[0,-1999.8353969999991,0],[0,-2739.3665045400003,0],[0,-1999.8353969999991,0],[0,-2739.3665045400003,0],[0,-1999.8353969999991,0],[0,-999.9176984999996,0]],\"Q\":[[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,-900,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-1800,0],[0,-900,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0]],\"S\":[[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,-1350,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-1350,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0]],\"SL\":[[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,-1350,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2025,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-675,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0]],\"SR\":[[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,-675,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-1350,0],[0,-2025,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-2700,0],[0,-1350,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0]],\"WXp\":[[1920,0,0],[3840,0,0],[3840,0,0],[3840,0,0],[3840,0,0],[3840,0,0],[3840,0,0],[3840,0,0],[2064.0000000000005,-1440,0],[288.0000000000007,-2880,0],[288.0000000000007,-2880,0],[288.0000000000007,-2880,0],[287.999999999999,-2880,0],[287.99999999999727,-2880,0],[287.999999999999,-2880,0],[288.0000000000007,-2880,0],[288.0000000000007,-2880,0],[288.0000000000007,-2880,0],[287.999999999999,-2880,0],[287.99999999999727,-2880,0],[287.999999999999,-2880,0],[288.0000000000007,-2880,0],[288.0000000000007,-2880,0],[288.0000000000007,-2880,0],[234.00000000000057,-540,0],[180.00000000000043,1800,0],[180.00000000000043,1800,0],[180.00000000000043,1800,0],[179.99999999999937,1800,0],[179.9999999999983,1800,0],[179.99999999999937,1800,0],[180.00000000000043,1800,0],[180.00000000000043,1800,0],[180.00000000000043,1800,0],[179.99999999999937,1800,0],[179.9999999999983,1800,0],[179.99999999999937,1800,0],[180.00000000000043,1800,0],[180.00000000000043,1800,0],[180.00000000000043,1800,0],[1290.0000000000002,900,0],[2400,0,0],[2400,0,0],[2400,0,0],[2400,0,0],[2400,0,0],[2400,0,0],[2400,0,0],[1200,0,0]],\"WXm\":[[-1200,0,0],[-2400,0,0],[-2400,0,0],[-2400,0,0],[-2400,0,0],[-2400,0,0],[-2400,0,0],[-2400,0,0],[-1290.0000000000002,900,0],[-180.00000000000043,1800,0],[-180.00000000000043,1800,0],[-180.00000000000043,1800,0],[-179.99999999999937,1800,0],[-179.9999999999983,1800,0],[-179.99999999999937,1800,0],[-180.00000000000043,1800,0],[-180.00000000000043,1800,0],[-180.00000000000043,1800,0],[-179.99999999999937,1800,0],[-179.9999999999983,1800,0],[-179.99999999999937,1800,0],[-180.00000000000043,1800,0],[-180.00000000000043,1800,0],[-180.00000000000043,1800,0],[-234.00000000000057,-540,0],[-288.0000000000007,-2880,0],[-288.0000000000007,-2880,0],[-288.0000000000007,-2880,0],[-287.999999999999,-2880,0],[-287.99999999999727,-2880,0],[-287.999999999999,-2880,0],[-288.0000000000007,-2880,0],[-288.0000000000007,-2880,0],[-288.0000000000007,-2880,0],[-287.999999999999,-2880,0],[-287.99999999999727,-2880,0],[-287.999999999999,-2880,0],[-288.0000000000007,-2880,0],[-288.0000000000007,-2880,0],[-288.0000000000007,-2880,0],[-2064.0000000000005,-1440,0],[-3840,0,0],[-3840,0,0],[-3840,0,0],[-3840,0,0],[-3840,0,0],[-3840,0,0],[-3840,0,0],[-1920,0,0]]},\"schedule\":{\"Columns\":{\"length\":16,\"mass\":1793.8191999999983},\"Rafters\":{\"length\":24.119701490690126,\"mass\":1799.3932142598132}},\"cases\":[{\"name\":\"G\",\"factors\":{\"G\":1}},{\"name\":\"Q\",\"factors\":{\"Q\":1}},{\"name\":\"S\",\"factors\":{\"S\":1}},{\"name\":\"SL\",\"factors\":{\"SL\":1}},{\"name\":\"SR\",\"factors\":{\"SR\":1}},{\"name\":\"WXp\",\"factors\":{\"WXp\":1}},{\"name\":\"WXm\",\"factors\":{\"WXm\":1}},{\"name\":\"SLS_Q\",\"factors\":{\"G\":1,\"Q\":1}},{\"name\":\"ULS_Q\",\"factors\":{\"G\":1.35,\"Q\":1.5}},{\"name\":\"SLS_S\",\"factors\":{\"G\":1,\"S\":1}},{\"name\":\"ULS_S\",\"factors\":{\"G\":1.35,\"S\":1.5}},{\"name\":\"SLS_SL\",\"factors\":{\"G\":1,\"SL\":1}},{\"name\":\"ULS_SL\",\"factors\":{\"G\":1.35,\"SL\":1.5}},{\"name\":\"SLS_SR\",\"factors\":{\"G\":1,\"SR\":1}},{\"name\":\"ULS_SR\",\"factors\":{\"G\":1.35,\"SR\":1.5}},{\"name\":\"SLS_WXp\",\"factors\":{\"G\":1,\"WXp\":1}},{\"name\":\"ULS_WXp\",\"factors\":{\"G\":1.35,\"WXp\":1.5}},{\"name\":\"SLS_WXm\",\"factors\":{\"G\":1,\"WXm\":1}},{\"name\":\"ULS_WXm\",\"factors\":{\"G\":1.35,\"WXm\":1.5}}],\"params\":{\"version\":1,\"spatial\":false,\"span\":24,\"height\":8,\"rise\":1.2,\"ridge\":0.5,\"bays\":5,\"spacing\":6,\"roofPanels\":8,\"wallPanels\":4,\"division\":2,\"pinned\":false,\"braced\":true,\"haunch\":0,\"roof\":0.2,\"wall\":0.15,\"live\":0.4,\"snow\":0.6,\"wind\":0.8,\"pressure\":0.8,\"suction\":0.5,\"internal\":0,\"drift\":300,\"deflection\":250,\"grade\":\"S355\",\"sections\":{\"Columns\":\"HEB 300\",\"Rafters\":\"IPE 450\",\"Ties\":\"RHS 160×100×6\",\"Purlins\":\"IPE 160\",\"Girts\":\"IPE 140\",\"Braces\":\"CHS 88.9×5\"},\"endSections\":{},\"rotate\":[]},\"nodes\":[[0,0,0],[0,1,0],[0,2,0],[0,3,0],[0,4,0],[0,5,0],[0,6,0],[0,7,0],[0,8,0],[0.75,8.075,0],[1.5,8.15,0],[2.25,8.225,0],[3,8.3,0],[3.75,8.375,0],[4.5,8.45,0],[5.25,8.525,0],[6,8.6,0],[6.75,8.674999999999999,0],[7.5,8.75,0],[8.25,8.825,0],[9,8.899999999999999,0],[9.75,8.975,0],[10.5,9.049999999999999,0],[11.25,9.125,0],[12,9.2,0],[12.75,9.125,0],[13.5,9.049999999999999,0],[14.25,8.975,0],[15,8.899999999999999,0],[15.75,8.825,0],[16.5,8.75,0],[17.25,8.674999999999999,0],[18,8.6,0],[18.75,8.525,0],[19.5,8.45,0],[20.25,8.375,0],[21,8.3,0],[21.75,8.225,0],[22.5,8.15,0],[23.25,8.075,0],[24,8,0],[24,7,0],[24,6,0],[24,5,0],[24,4,0],[24,3,0],[24,2,0],[24,1,0],[24,0,0]],\"bars\":[{\"a\":1,\"b\":2,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":2,\"b\":3,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":3,\"b\":4,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":4,\"b\":5,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":5,\"b\":6,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":6,\"b\":7,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":7,\"b\":8,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":8,\"b\":9,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":9,\"b\":10,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":10,\"b\":11,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840669},{\"a\":11,\"b\":12,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":12,\"b\":13,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840669},{\"a\":13,\"b\":14,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":14,\"b\":15,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":15,\"b\":16,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840669},{\"a\":16,\"b\":17,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":17,\"b\":18,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":18,\"b\":19,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840669},{\"a\":19,\"b\":20,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":20,\"b\":21,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":21,\"b\":22,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840669},{\"a\":22,\"b\":23,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":23,\"b\":24,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840669},{\"a\":24,\"b\":25,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":25,\"b\":26,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":26,\"b\":27,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840669},{\"a\":27,\"b\":28,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":28,\"b\":29,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840669},{\"a\":29,\"b\":30,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":30,\"b\":31,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":31,\"b\":32,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840669},{\"a\":32,\"b\":33,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":33,\"b\":34,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":34,\"b\":35,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840669},{\"a\":35,\"b\":36,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":36,\"b\":37,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":37,\"b\":38,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840669},{\"a\":38,\"b\":39,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":39,\"b\":40,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840669},{\"a\":40,\"b\":41,\"family\":\"Rafters\",\"group\":\"Rafters\",\"frame\":1,\"bay\":0,\"length\":0.7537406715840667},{\"a\":41,\"b\":42,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":42,\"b\":43,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":43,\"b\":44,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":44,\"b\":45,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":45,\"b\":46,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":46,\"b\":47,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":47,\"b\":48,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1},{\"a\":48,\"b\":49,\"family\":\"Columns\",\"group\":\"Columns\",\"frame\":1,\"bay\":0,\"length\":1}],\"frames\":[[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49]],\"supports\":[1,49],\"ridge\":[25],\"eaves\":[9,41]}")
_BEAM_HEADER["portal"] = _PORTAL

def _apply_portal(part):
    km = KratosMultiphysics
    load = km.KratosGlobals.GetVariable("POINT_LOAD")
    case = _PORTAL["cases"][int(part.ProcessInfo[km.STEP])-1]
    if len(part.Elements) != len(_PORTAL["bars"]) or len(part.Nodes) != len(_PORTAL["nodes"]) or len(part.Conditions) != len(part.Nodes):
        raise RuntimeError("Regenerate the portal mesh and its load conditions")
    if part.ProcessInfo[km.STEP] == 1:
        for el in part.Elements:
            b = _PORTAL["bars"][el.Id-1]
            a, c = el.GetNodes()
            if [a.Id,c.Id] != [b["a"],b["b"]] or any(abs(x-y)>1e-8 for n in (a,c) for x,y in zip((n.X0,n.Y0,n.Z0),_PORTAL["nodes"][n.Id-1])):
                raise RuntimeError("Portal geometry changed. Regenerate the case.")
            if _PORTAL["params"]["spatial"] and b["family"] != "Braces":
                dx,dy = c.X0-a.X0,c.Y0-a.Y0
                axis = [-dy/b["length"],dx/b["length"],0.] if b["frame"] else [0.,1.,0.]
                el.SetValue(km.KratosGlobals.GetVariable("LOCAL_AXIS_2"), km.Array3(axis))
    for node in part.Nodes:
        for var in (km.DISPLACEMENT, km.ROTATION):
            node.SetSolutionStepValue(var,km.Array3([0.,0.,0.]))
    for cond in part.Conditions:
        node = cond.GetNodes()[0]
        v = km.Vector(3)
        for i in range(3):
            v[i] = sum(f*_PORTAL["loads"][key][node.Id-1][i] for key,f in case["factors"].items())
        cond.SetValue(load, v)

def _portal_frame(frame,part):
    km = KratosMultiphysics
    frame["case"] = _PORTAL["cases"][frame["step"]-1]["name"]
    frame["reactions"] = [{"node":i,"force":list(part.GetNode(i).GetSolutionStepValue(km.REACTION)),
                           "moment":list(part.GetNode(i).GetSolutionStepValue(km.KratosGlobals.GetVariable("REACTION_MOMENT")))}
                          for i in _PORTAL["supports"]]
    for m in frame["members"]:
        bar = _PORTAL["bars"][m["element"]-1]
        m.update({key:bar[key] for key in ("group","frame","bay")})
    print("Portal load case",frame["case"])
    _portal_collect(frame)

_PORTAL_ENVELOPE = {}
_PORTAL_SLS = []
_PORTAL_REACTIONS = []

def _portal_collect(frame):
    import csv
    name = frame["case"]
    p = _PORTAL["params"]
    labels = ["N","Vy","Vz","T","My","Mz"] if p["spatial"] else ["N","Vy","Mz"]
    u = {n["id"]:n["u"] for m in frame["members"] for n in m["nodes"]}
    if name.startswith("SLS_"):
        drift = max((u[i][0]**2+u[i][2]**2)**.5 for i in _PORTAL["eaves"])
        roof = max(abs(u[i][1]) for m in frame["members"] if "Rafters" in m["group"] for i in (n["id"] for n in m["nodes"]))
        _PORTAL_SLS.append([name,1000*drift,1000*roof,max(drift*p["drift"]/p["height"],roof*p["deflection"]/p["span"])])
    for r in frame["reactions"]:
        _PORTAL_REACTIONS.append([name,r["node"],*r["force"],*r["moment"]])
    for m in frame["members"]:
        for sample in m["samples"]:
            for key,v in zip(labels,sample["values"]):
                pair = _PORTAL_ENVELOPE.setdefault((m["group"],key),[(v,name,m["element"])]*2)
                if v<pair[0][0]: pair[0]=(v,name,m["element"])
                if v>pair[1][0]: pair[1]=(v,name,m["element"])
    if frame["step"] != len(_PORTAL["cases"]):
        return
    schedule = [[key,item["length"],item["mass"]] for key,item in _PORTAL["schedule"].items()]
    envelope = [[g,k,*lo,*hi] for (g,k),(lo,hi) in sorted(_PORTAL_ENVELOPE.items())]
    def path(key):
        return os.path.join(os.path.dirname(_BEAM_PATH),"portal-"+key)
    def table(key,title,columns,rows):
        with open(path(key+".csv"),"w",newline="",encoding="utf-8") as file:
            csv.writer(file).writerows([columns,*rows])
        def row(values,tag):
            return "<tr>"+"".join("<%s>%s</%s>"%(tag,format(x,".5g") if isinstance(x,float) else x,tag) for x in values)+"</tr>"
        return "<h2>"+title+"</h2><table>"+row(columns,"th")+"".join(row(r,"td") for r in rows)+"</table>"
    with open(path("report.html"),"w",encoding="utf-8") as file:
        file.write("""<!doctype html><meta charset=utf-8><title>Industrial portal</title>
        <style>body{font:15px system-ui;margin:4%;color:#142d40}th{background:#12475b;color:white}td,th{padding:.35em .6em;text-align:right}tr:nth-child(odd){background:#edf5f6}table{border-collapse:collapse;font-variant-numeric:tabular-nums}tr{break-inside:avoid}</style>
        <h1>Industrial portal · linear static analysis</h1>
        <p>Illustrative combinations only. Check stability, member resistance, connections and local design actions separately.</p>""")
        file.write("<p>Span %.3g m · eave drift limit %.3g mm · vertical roof limit %.3g mm. Ratios above 1 exceed a limit.</p>"%(p["span"],1000*p["height"]/p["drift"],1000*p["span"]/p["deflection"]))
        file.write(table("service","Serviceability",["Case","Drift mm","Roof mm","Max ratio"],_PORTAL_SLS))
        file.write(table("schedule","Modelled members",["Group","Length m","Mass kg"],schedule))
        file.write(table("envelopes","Sample extrema across all cases · N and N·m",["Group","Local","Min","Case","Element","Max","Case","Element"],envelope))
        file.write(table("reactions","Global reactions · N and N·m",["Case","Node","Fx","Fy","Fz","Mx","My","Mz"],_PORTAL_REACTIONS))


def _beam_start():
    km = KratosMultiphysics
    with open(_BEAM_PATH, "w", encoding="utf-8") as file:
        file.write(json.dumps(_BEAM_HEADER, allow_nan=False) + "\n")
    if _BEAM_HEADER["form"].startswith("NonLinear"):
        name = _BEAM_HEADER["form"] + str(_BEAM_HEADER["dimension"]) + "D2N"
        probe = km.Model()
        part = probe.CreateModelPart("BeamProbe")
        part.CreateNewNode(1, 0., 0., 0.)
        part.CreateNewNode(2, 1., 0., 0.)
        try:
            part.CreateNewElement(name, 1, [1,2], part.CreateNewProperties(1))
        except RuntimeError as err:
            raise RuntimeError(name + " is unavailable. Select a Kratos build with nonlinear Timoshenko beams or choose a linear formulation explicitly.") from err

def _beam_write(part):
    km = KratosMultiphysics
    info = part.ProcessInfo
    frame = {"step": int(info[km.STEP]), "time": float(info[km.TIME]), "members": []}
    for el in part.Elements:
        nodes = list(el.GetNodes())
        if len(nodes) != 2:
            continue
        def read(name):
            return list(el.CalculateOnIntegrationPoints(km.KratosGlobals.GetVariable(name), info))
        points = el.GetIntegrationPoints()
        names = ["AXIAL_FORCE", "SHEAR_FORCE", "BENDING_MOMENT"]
        source = "Kratos"
        if _PORTAL["bars"][el.Id-1]["family"] == "Braces":
            axis = [nodes[1].X0-nodes[0].X0,nodes[1].Y0-nodes[0].Y0,nodes[1].Z0-nodes[0].Z0]
            du = nodes[1].GetSolutionStepValue(km.DISPLACEMENT) - nodes[0].GetSolutionStepValue(km.DISPLACEMENT)
            strain = sum(axis[i]*du[i] for i in range(3))/sum(v*v for v in axis)
            axial = strain*el.Properties[km.YOUNG_MODULUS]*el.Properties[km.KratosGlobals.GetVariable("CROSS_AREA")]
            forces = [[v]*len(points) for v in (axial,0,0,0,0,0)]
            source = "Linear truss EA strain"
        elif False:
            def prop(key):
                return el.Properties[km.KratosGlobals.GetVariable(key)]
            E = prop("YOUNG_MODULUS")
            G = E / (2*(1+prop("POISSON_RATIO")))
            stiffness = [E*prop("CROSS_AREA"), G*prop("AREA_EFFECTIVE_Y"), G*prop("AREA_EFFECTIVE_Z"), G*prop("IT"), E*prop("I22"), E*prop("I33")]
            strains = ["AXIAL_STRAIN","SHEAR_STRAIN_Y","SHEAR_STRAIN_Z","BENDING_STRAIN_X","BENDING_STRAIN_Y","BENDING_STRAIN_Z"]
            forces = [[k*v for v in read(key)] for key,k in zip(strains,stiffness)]
            source = "Elastic recovery from Kratos generalized strains"
        else:
            forces = [read(name) for name in names]
        if not points or any(len(v)!=len(points) for v in forces):
            raise RuntimeError("Missing beam integration-point values for element " + str(el.Id))
        frame["members"].append({
            "element": el.Id, "property": el.Properties.Id, "source": source,
            "nodes": [{"id": n.Id, "x": [n.X0,n.Y0,n.Z0], "u": list(n.GetSolutionStepValue(km.DISPLACEMENT)),
                       "r": list(n.GetSolutionStepValue(km.ROTATION))} for n in nodes],
            "samples": [{"x":list(x), "values":[v[i] for v in forces]} for i,x in enumerate(points)]
        })
    _portal_frame(frame,part)
    if frame["members"]:
        with open(_BEAM_PATH, "a", encoding="utf-8") as file:
            file.write(json.dumps(frame,allow_nan=False)+"\n")

def CreateAnalysisStageWithFlushInstance(cls, global_model, parameters):
    class AnalysisStageWithFlush(cls):

        def __init__(self, model, project_parameters, flush_frequency=10.0):
            super().__init__(model, project_parameters)
            self.flush_frequency = flush_frequency
            self.last_flush = time.time()
            sys.stdout.flush()

        def SolveSolutionStep(self):
            try:
                _apply_portal(self._GetSolver().GetComputingModelPart())
                solver_result = super().SolveSolutionStep()
            except Exception as error:
                self._kkss_write_convergence(None, None, error)
                raise
            solver = self._GetSolver()
            settings = solver.settings
            analysis_type = settings["analysis_type"].GetString() if settings.Has("analysis_type") else "unavailable"
            convergence = solver_result if analysis_type == "non_linear" and isinstance(solver_result, bool) else None
            self._kkss_write_convergence(convergence, solver_result if isinstance(solver_result, bool) else None)
            return solver_result

        def _kkss_monitor_record(self, record):
            record.update({"adapter": "kkss.structural-convergence", "version": 2})
            with open(os.path.join(os.path.dirname(__file__), "kkss-convergence-v2.jsonl"), "a", encoding="utf-8") as monitor:
                monitor.write(json.dumps(record, sort_keys=True, allow_nan=False) + "\n")
                monitor.flush()

        def _kkss_write_convergence(self, converged, solver_result, error=None):
            solver = self._GetSolver()
            info = solver.GetComputingModelPart().ProcessInfo
            settings = solver.settings
            analysis_type = settings["analysis_type"].GetString() if settings.Has("analysis_type") else "unavailable"
            criterion = settings["convergence_criterion"].GetString() if settings.Has("convergence_criterion") else "unavailable"
            record = {
                "event": "step",
                "iteration": int(info[KratosMultiphysics.STEP]),
                "time": float(info[KratosMultiphysics.TIME]),
                "converged": converged,
                "solverStepResult": solver_result,
                "analysisType": analysis_type,
                "criterion": criterion,
                "residualDefinition": "For residual_criterion: Kratos ResidualCriteria L2 norm of the free-DOF RHS divided by active DOF count; convergence_ratio is current/reference norm. Physical units are undeclared.",
                "runtime": {"kratosVersion": KratosMultiphysics.KratosGlobals.Kernel.Version(), "pythonVersion": sys.version.split()[0]},
            }
            for name in ["residual_relative_tolerance", "residual_absolute_tolerance", "displacement_relative_tolerance", "displacement_absolute_tolerance", "max_iteration"]:
                if settings.Has(name):
                    record.setdefault("criterionParameters", {})[name] = settings[name].GetDouble() if name != "max_iteration" else settings[name].GetInt()
            # Only ResidualCriteria owns these ProcessInfo values. Other
            # criteria may leave old values from a prior step in place.
            residual_criterion = analysis_type == "non_linear" and criterion.lower() == "residual_criterion"
            variables = [("nonlinearIteration", "NL_ITERATION_NUMBER")]
            if residual_criterion:
                variables = [("residual", "RESIDUAL_NORM"), ("convergenceRatio", "CONVERGENCE_RATIO")] + variables
            for key, name in variables:
                variable = getattr(KratosMultiphysics, name, None)
                if variable is not None and info.Has(variable):
                    value = float(info[variable])
                    if math.isfinite(value) and value >= 0:
                        record[key] = int(value) if key == "nonlinearIteration" else value
            if "residual" not in record:
                if analysis_type == "linear":
                    record["residualUnavailableReason"] = "The linear strategy completed without evaluating an iterative convergence criterion."
                elif criterion.lower() != "residual_criterion":
                    record["residualUnavailableReason"] = "The selected convergence criterion does not publish a residual norm."
                else:
                    record["residualUnavailableReason"] = "The solver did not publish RESIDUAL_NORM for this step."
            if error is not None:
                record["error"] = str(error)
            self._kkss_monitor_record(record)

        def Finalize(self):
            super().Finalize()
            self._kkss_monitor_record({"event": "end", "completed": True})

        def Initialize(self):
            super().Initialize()
            sys.stdout.flush()
            self._kkss_live_monitors = None
            try:
                _kkss_live_config = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kkss-live-monitors.json")
                if os.path.exists(_kkss_live_config):
                    import kkss_live_monitors
                    self._kkss_live_monitors = kkss_live_monitors.KkssLiveMonitors(self)
            except Exception as _kkss_live_error:
                print("[live monitors unavailable] %s" % _kkss_live_error)
                sys.stdout.flush()

        def FinalizeSolutionStep(self):
            super().FinalizeSolutionStep()
            _beam_write(self._GetSolver().GetComputingModelPart())
            _kkss_live = getattr(self, "_kkss_live_monitors", None)
            if _kkss_live is not None:
                try:
                    _kkss_live.Write()
                except Exception as _kkss_live_error:
                    print("[live monitors unavailable] %s" % _kkss_live_error)
                    sys.stdout.flush()

            if self.parallel_type == "OpenMP":
                now = time.time()
                if now - self.last_flush > self.flush_frequency:
                    sys.stdout.flush()
                    self.last_flush = now

        def KeepAdvancingSolutionLoop(self):
            if not super().KeepAdvancingSolutionLoop():
                return False
            if StopRequested():
                # Leaving the loop here runs the normal Finalize, which closes
                # the last result file instead of truncating it.
                print("[stop requested - finalizing]")
                sys.stdout.flush()
                return False
            return True

    return AnalysisStageWithFlush(global_model, parameters)

if __name__ == "__main__":

    try:
        os.remove(os.path.join(os.path.dirname(__file__), "kkss-convergence-v2.jsonl"))
    except FileNotFoundError:
        pass

    with open("ProjectParameters.json", 'r') as parameter_file:
        parameters = KratosMultiphysics.Parameters(parameter_file.read())

    analysis_stage_module_name = parameters["analysis_stage"].GetString()
    analysis_stage_class_name = analysis_stage_module_name.split('.')[-1]
    # Acronym stages: title-casing gives RansAnalysis, but the class is RANSAnalysis.
    analysis_stage_class_name = {"rans_analysis": "RANSAnalysis"}.get(
        analysis_stage_class_name,
        ''.join(x.title() for x in analysis_stage_class_name.split('_')))

    analysis_stage_module = importlib.import_module(analysis_stage_module_name)
    analysis_stage_class = getattr(analysis_stage_module, analysis_stage_class_name)

    _beam_start()
    global_model = KratosMultiphysics.Model()
    simulation = CreateAnalysisStageWithFlushInstance(analysis_stage_class, global_model, parameters)
    _kkss_track = KkssTrackStart()
    _kkss_outcome = None
    try:
        simulation.Run()
    except (KeyboardInterrupt, SystemExit):
        raise
    except Exception as _kkss_error:
        _kkss_outcome = ("failed", "%s: %s" % (type(_kkss_error).__name__, _kkss_error), 1)
        raise
    else:
        _kkss_outcome = ("finished", None, 0)
    finally:
        KkssTrackExit(_kkss_track, _kkss_outcome)
