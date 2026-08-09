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
  values = raw.scan(/-?\d+/)
  line.x1 = values[0].to_i
  line.y1 =values[1].to_i
  line.x2 = values[2].to_i
  line.y2 =values[3].to_i
  return line
end

def count_overlaps(no_diag)
  points = {}
  $data.each {
    |line|
    next if no_diag and line.x1 != line.x2 and line.y1 != line.y2
    if line.x1 <= line.x2
      start_x = line.x1
      end_x = line.x2
      start_y = line.y1
      end_y = line.y2
    else 
      start_x = line.x2
      end_x = line.x1
      start_y = line.y2
      end_y = line.y1
    end
    step_y = end_y >= start_y ? 1 : -1
    if line.x1 != line.x2 and line.y1 != line.y2
      (start_x..end_x).zip(start_y.step(end_y, step_y)) {
          |x, y|
          points[[x, y]] ? points[[x, y]] += 1 : points[[x, y]] = 1
        }
    else
      (start_x..end_x).map {
        |x|
        start_y.step(end_y, step_y) {
          |y|
          points[[x, y]] ? points[[x, y]] += 1 : points[[x, y]] = 1
        }
      }
    end
  }
  return points.values.sum { |c| c > 1 ? 1 : 0 }
end

if __FILE__ == $0
    args = parse_args
    t = Time.now
    $data = nil
    File.open("#{File.dirname($0)}/inputs/#{File.basename($0, ".*")}.txt", "r") do |f|
      $data = f.read.split("\n").map{ |line| parse_input(line)}
    end
    puts count_overlaps(args.part == "1")
    puts Time.now - t
end
