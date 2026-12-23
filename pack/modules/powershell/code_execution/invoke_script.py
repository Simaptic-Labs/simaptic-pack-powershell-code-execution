from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        params = context.params
        script_end = "\nInvoke-Script"

        if params["File"]:
            encoded_script = params["File"].get_base64_file()
            script_end += f" -EncodedScript '{encoded_script}'"
        elif params["ScriptUrl"]:
            script_end += " -ScriptUrl '" + str(params["ScriptUrl"]) + "'"

        script_end += " -FunctionCommand '" + str(params["FunctionCommand"]) + "'"

        return context.finish(script_end)
