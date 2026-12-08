/**
 * Solution to the 2026/12/08 Advent of Code puzzle
 */

#include "utils.hpp"
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

int main(int argc, char *argv[]) {
  if (argc != 2) {
    std::cerr << "Usage: ./08 <path/to/puzzle>" << std::endl;
    return 1;
  }

  std::ifstream puzzle(argv[1]);
  if (!puzzle.is_open()) {
    std::cerr << "ERROR: Unable to open puzzle \"" << argv[1] << '\"'
              << std::endl;
    return 1;
  }

  unsigned long head, start, len;
  std::string ln, seed;
  while (std::getline(puzzle, ln)) {
    if (ln.find("Seed") != std::string::npos) {
      std::vector<std::string> s = split(ln, "Seed: ");
      seed = s[1];
    } else if (ln.find("start") != std::string::npos) {
      std::vector<std::string> s = split(ln, "Password start: ");
      start = std::stoul(s[1]);
    } else if (ln.find("length") != std::string::npos) {
      std::vector<std::string> s = split(ln, "Password length: ");
      len = std::stoul(s[1]);
    }
  }
  puzzle.close();

  head = 0;
  while (seed.size() < start + len) {
    std::string s = seed.substr(head, head + 1);
    std::reverse(s.begin(), s.end());
    seed += s;
    ++head;
  }
  std::string part_one = seed.substr(start - 1, len);
  std::cout << "The password is " << part_one << std::endl;

  return 0;
}
