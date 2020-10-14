from conans import ConanFile, tools


class IntelMKLConan(ConanFile):
    name = "intel_mkl"
    version = "2020.3"
    settings = {"os": ["Linux"], "compiler": None, "arch": ["x86_64"]}
    description = "Intel Math Kernel Library"
    url = "None"
    license = "None"
    author = "None"
    topics = None
    exports_sources = "include*", "lib*"

    def package(self):
        self.copy("*")

    def package_info(self):
        self.cpp_info.libs = ["mkl_rt"]

        if self.settings.compiler == "gcc":
            self.cpp_info.libs.append("pthread")
            self.cpp_info.libs.append("m")
            self.cpp_info.libs.append("dl")
