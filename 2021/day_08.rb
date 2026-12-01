require 'optparse'
require 'ostruct'

def parse_args
  args = OpenStruct.new
  OptionParser.new do |arg|
    arg.on('-p', '--part PART', 'The part you\'re solving') { |a| args.part = a }
  end.parse!
  if not args.part
    raise "Which part are you solving?"
  end
  return args
end

def parse_input(raw)
  line = OpenStruct.new
  line.patterns = raw.split(" | ")[0].split(" ")
  line.value = raw.split(" | ")[1].split(" ")
  return line
end

def diff_str(str1, str2)
  s1 = str1.chars
  s2 = str2.chars
  s1.size >= s2.size ? (s1 - s2).join : (s2 - s1).join
end

def wire(patterns)
  one = patterns.find { |pattern| pattern.length == 2 }
  four = patterns.find { |pattern| pattern.length == 4 }
  seven = patterns.find { |pattern| pattern.length == 3 }
  eight = patterns.find { |pattern| pattern.length == 7 }

  a = diff_str(seven, one)

  length_six = patterns.filter { |pattern| pattern.length == 6 }
  cde = length_six.map { |pattern| diff_str(eight, pattern) }

  c = cde.delete_at(cde.find_index { |segment| one.include?(segment) })
  f = diff_str(one, c)
  d  = cde.delete_at(cde.find_index { |segment| four.include?(segment) })
  e = cde[0]
  b = diff_str(four, c + d + f)
  g = diff_str("abcdefg", a + b + c + d + e + f)

  wires = Hash[]
  wires[a] = "a"
  wires[b] = "b"
  wires[c] = "c"
  wires[d] = "d"
  wires[e] = "e"
  wires[f] = "f"
  wires[g] = "g"
  return wires
end

def decode(item)
  wires = wire(item.patterns)
  patterns_to_digits = Hash[item.patterns.map { |pattern| [pattern.split("").sort.join, $digits[pattern.chars.map { |char| wires[char]}.sort.join]] }]
  return item.value.map { |pattern| patterns_to_digits[pattern.split("").sort.join]}.join.to_i
end

if __FILE__ == $0
    args = parse_args
    t = Time.now
    $data = nil
    File.open("#{File.dirname($0)}/inputs/#{File.basename($0, ".*")}.txt", "r") do |f|
      $data = f.read.split("\n").map{ |line| parse_input(line)}
    end
    if args.part == "1"
      puts $data.sum {
        |item|
        item.value.count {
          |digit|
          [2, 3, 4, 7].include? digit.length
        }
      }
    else
      $digits = {
        "abcefg" => "0",
        "cf" => "1",
        "acdeg" => "2",
        "acdfg" => "3",
        "bcdf" => "4",
        "abdfg" => "5",
        "abdefg" => "6",
        "acf" => "7",
        "abcdefg" => "8",
        "abcdfg" => "9",
      }
      puts $data.sum { |item| decode(item)}
    end
    puts Time.now - t
end
