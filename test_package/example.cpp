#include <mkl.h>

#include <array>

#define N 2000


int main() {
  mkl_set_num_threads(1);

  std::array<float, N> x;
  std::array<float, N * N> XTX;
  x[0] = 10;
  for (int i = 0; i < 10'000; ++i) {
    cblas_ssyr(CblasColMajor, CblasUpper, N, 1, x.data(), 1, XTX.data(), N);
  }
}
