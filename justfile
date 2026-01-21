uv := '/home/pi/.local/bin/uv'
pi := 'switchgrass-circle'
project_dir := '/home/pi/flippy-dots'

run: (run_module 'flippy_dots')

run_module module: sync
    ssh -t '{{ pi }}' 'cd "{{project_dir}}" && sudo "{{ uv }}" run python -m "{{ module }}"'

ssh:
    ssh '{{ pi }}'

sync: sync_code sync_frames
   
sync_code:
    rsync -avz --exclude='/.git' --filter="dir-merge,- .gitignore" ./ '{{ pi }}:{{ project_dir }}' > /dev/null

sync_frames:
    rsync -avz frames.bin '{{ pi }}:{{ project_dir }}' > /dev/null
