from conans import ConanFile, tools


class IntelMKLConan(ConanFile):
    name = "intel_mkl"
    version = "2019.2"
    settings = "os", "compiler", "build_type", "arch"
    description = "Intel Math Kernel Library"
    url = "None"
    license = "None"
    author = "None"
    topics = None

    def package(self):
        self.copy("*", dst="lib", src="lib")
        self.copy("*", dst="include", src="include")

    def package_info(self):
        self.cpp_info.libs = ["mkl_rt"]

        if self.settings.os == "Linux":
            self.cpp_info.libs.append("pthread")
            self.cpp_info.libs.append("m")
            self.cpp_info.libs.append("dl")
