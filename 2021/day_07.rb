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

if __FILE__ == $0
    args = parse_args
    t = Time.now
    $data = nil
    File.open("#{File.dirname($0)}/inputs/#{File.basename($0, ".*")}.txt", "r") do |f|
      $data = f.read.split(",").map { |x| x.to_i }
    end
    x_min, x_max = $data.minmax
    if args.part == "1"
      puts (x_min..x_max).map {
        |x|
        $data.sum { |c| (c - x).abs }
      }.min
    else
      puts (x_min..x_max).map {
        |x|
        $data.sum { |c| (c - x).abs * ((c - x).abs + 1) / 2 }
      }.min
    end
    puts Time.now - t
end
