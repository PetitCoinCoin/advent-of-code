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

def grow(days)
  day = 0
  until day == days
    next_state = {}
    (0..8).map {
      |age|
      if age == 7
        next_state[age - 1] += $data[age]  # Existing fishes with new cycle handled first as we map age from 0 to 8
      elsif age > 0
        next_state[age - 1] = $data[age]
      else
        next_state[6] = $data[age]
        next_state[8] = $data[age]
      end
    }
    $data = next_state
    day += 1
  end
end

if __FILE__ == $0
    args = parse_args
    t = Time.now
    $data = {}
    (0..8).map { |i| $data[i] = 0 }
    File.open("#{File.dirname($0)}/inputs/#{File.basename($0, ".*")}.txt", "r") do |f|
      f.read.split(",").each { |x| $data[x.to_i] += 1 }
    end
    days = args.part == "1" ? 80 : 256
    grow(days)
    puts $data.values.sum
    puts Time.now - t
end
