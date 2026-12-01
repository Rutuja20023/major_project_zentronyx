import subprocess
import logging
from typing import List, Optional, Dict, Any

logger = logging.getLogger("zentronyx.process.executor")


class ProcessExecutionResult:
    def __init__(
        self,
        exit_code: int,
        stdout: str,
        stderr: str,
        timed_out: bool = False,
        execution_time_ms: int = 0
    ):
        self.exit_code = exit_code
        self.stdout = stdout
        self.stderr = stderr
        self.timed_out = timed_out
        self.execution_time_ms = execution_time_ms


class ProcessExecutor:
    """
    Safe Process Execution Abstraction.
    Strictly forbids shell=True for user inputs and executes command vectors directly.
    """

    @staticmethod
    def run_command(
        cmd: List[str],
        cwd: Optional[str] = None,
        timeout_seconds: int = 60,
        env: Optional[Dict[str, str]] = None
    ) -> ProcessExecutionResult:
        if not cmd or not isinstance(cmd, list):
            raise ValueError("Command vector must be a non-empty list of strings.")

        # Resolve binary path using shutil.which and virtualenv Scripts directory fallback
        import shutil
        import sys
        from pathlib import Path

        bin_name = cmd[0]
        resolved_bin = shutil.which(bin_name)
        if not resolved_bin:
            candidates = [
                Path(sys.executable).parent / f"{bin_name}.exe",
                Path(sys.executable).parent / bin_name,
                Path(__file__).resolve().parent.parent.parent / "venv" / "Scripts" / f"{bin_name}.exe",
                Path(__file__).resolve().parent.parent.parent / "venv" / "Scripts" / bin_name,
            ]
            for cand in candidates:
                if cand.exists():
                    resolved_bin = str(cand)
                    break

        executed_cmd = list(cmd)
        if resolved_bin:
            executed_cmd[0] = resolved_bin

        logger.info(f"Executing Process Vector: {' '.join(executed_cmd)} (Timeout: {timeout_seconds}s)")

        try:
            res = subprocess.run(
                executed_cmd,
                cwd=cwd,
                capture_output=True,
                text=True,
                timeout=timeout_seconds,
                shell=False,  # Strict command vector execution
                env=env
            )
            return ProcessExecutionResult(
                exit_code=res.returncode,
                stdout=res.stdout or "",
                stderr=res.stderr or "",
                timed_out=False
            )
        except subprocess.TimeoutExpired as te:
            logger.warning(f"Process execution timed out after {timeout_seconds}s: {cmd[0]}")
            stdout_str = te.stdout.decode("utf-8", errors="replace") if isinstance(te.stdout, bytes) else (te.stdout or "")
            stderr_str = te.stderr.decode("utf-8", errors="replace") if isinstance(te.stderr, bytes) else (te.stderr or "Process timed out.")
            return ProcessExecutionResult(
                exit_code=-1,
                stdout=stdout_str,
                stderr=stderr_str,
                timed_out=True
            )
        except Exception as e:
            logger.error(f"Process execution failed: {str(e)}")
            return ProcessExecutionResult(
                exit_code=-1,
                stdout="",
                stderr=str(e),
                timed_out=False
            )
