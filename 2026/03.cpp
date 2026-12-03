/**
 * Solution to the 2026/12/03 Advent of Code puzzle
 */

#include <cstddef>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

int main(int argc, char *argv[]) {
  if (argc != 2) {
    std::cerr << "Usage: ./03 <path/to/puzzle>" << std::endl;
    return 1;
  }

  std::ifstream puzzle(argv[1]);
  if (!puzzle.is_open()) {
    std::cerr << "ERROR: unable to open puzzle \"" << argv[1] << '\"'
              << std::endl;
    return 1;
  }

  std::vector<std::string> map;
  std::string ln;
  while (std::getline(puzzle, ln)) {
    map.push_back(ln);
  }
  puzzle.close();

  const int height = map.size();
  const int width = map[0].size();

  auto look_across = [&](int r, int sc) -> int {
    for (int idx = sc; idx < width; ++idx) {
      if (map[r][idx] == '#') return idx;
    }
    return -1;
  };

  unsigned long part_one = 0, part_two = 0;
  for (int r = 0; r < height; ++r) {
    for (int c = 0; c < width; ++c) {
      if (map[r][c] == '#') {
        int sc = c + 1;
        int rc = look_across(r, sc);
        while (rc > 0) {
          int br = r + rc - c;
          if (br < height && map[br][c] == '#' && map[br][rc] == '#') {
            ++part_one;
          }
          rc = look_across(r, rc + 1);
        }

        for (int lr = r + 1; lr < height; ++lr) {
          for (int lc = 0; lc < c; ++lc) {
            if (map[lr][lc] == '#') {
              int dr = lr - r;
              int dc = c - lc;
              if (lc + dr < width && lc + dr < height &&
                  map[lr + dc][lc + dr] == '#' && r + dc < height &&
                  c + dr < width && map[r + dc][c + dr] == '#') {
                ++part_two;
              }
            }
          }
        }
      }
    }
  }

  std::cout << "The map contains " << part_one << " squares" << std::endl;
  std::cout << "The map contains " << part_one + part_two << " squares"
            << std::endl;

  return 0;
}
