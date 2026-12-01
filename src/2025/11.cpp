/**
 * Solution to the 2025/12/11 Advent of Code puzzle
 */

#include "utils.hpp"
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>

unsigned long
follow(const std::string &device,
       std::unordered_map<std::string, std::set<std::string>> &rack,
       const std::string &end,
       std::unordered_map<std::string, unsigned long> &memo);

int main(int argc, char *argv[]) {
  if (argc != 2) {
    std::cerr << "Usage: ./11 <path/to/puzzle>" << std::endl;
    return 1;
  }

  std::ifstream puzzle(argv[1]);
  if (!puzzle.is_open()) {
    std::cerr << "ERROR: Unable to open puzzle \"" << argv[1] << '\"'
              << std::endl;
    return 1;
  }

  std::string ln;
  std::unordered_map<std::string, std::set<std::string>> paths;
  while (std::getline(puzzle, ln)) {
    std::vector<std::string> s = split(ln, ": ");
    std::vector<std::string> x = split(s[1], " ");
    paths[s[0]] = std::set<std::string>(x.begin(), x.end());
  }
  puzzle.close();

  std::unordered_map<std::string, unsigned long> memo;
  unsigned long part_one = follow("you", paths, "out", memo);
  std::cout << part_one << std::endl;

  return 0;
}

unsigned long
follow(const std::string &device,
       std::unordered_map<std::string, std::set<std::string>> &rack,
       const std::string &end,
       std::unordered_map<std::string, unsigned long> &memo) {

  if (memo.count(device)) return memo[device];

  unsigned long result;
  if (rack[device].count(end)) {
    result = 1;
  } else {
    result = 0;
    for (const std::string &d : rack[device]) {
      if (d == end) continue;
      result += follow(d, rack, end, memo);
    }
  }

  memo[device] = result;
  return result;
}
