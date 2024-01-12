import re
import sys
import os
import sys

def convert_dokuwiki_link(line):
    while True:
        # Convert links
        u = re.search(r'\[\[(.*?)\]\]', line)
        if u:
            u = u.group(1)
            # Trim whitespace from u
            u = u.strip()
            # Remove URL params
            u = u.split('?')[0]
            # Get link text
            t = ""
            if "|" in u:
                t = u.split('|')[1].strip()
                u = u.split('|')[0].strip()
            # Remove colon delimited URL
            if ":" not in u:
                # if no colon, then it's a local page, so add .md extension
                t = u
                u = u + '.md'
            elif t == "":
                t = u
            line = re.sub(r'\[\[(.*?)\]\]', r'[' + t + '](' + u + ')', line, count=1)
        else:
            break

    # Convert image links
    u = re.search(r'\{\{(.*?)\}\}', line)
    if u:
        u = u.group(1)
        # Trim whitespace from u
        u = u.strip()
        # Remove URL params
        u = u.split('?')[0]
        # Remove colon delimited URL
        if ":" in u:
            u = u.split(':')[-1]
        line = re.sub(r'\{\{(.*?)\}\}', r'![' + u + '](' + u + ')', line, count=1)

    return line

def convert_cpp_code_block(line):
    while True:
        # Convert code blocks
        u = re.search(r"\'\'(.*?)\'\'", line)
        if u:
            u = u.group(1)
            # Remove bold formatting within code blocks
            u = re.sub(r"\*\*(.*?)\*\*", r'\1', u)
            line = re.sub(r"\'\'(.*?)\'\'", r'```c++\n' + u + '\n```', line, count=1)
        else:
            break
    return line

def convert_table(line):
    numCells = 0
    # Convert table header
    numCells = line.count('^') - 1
    line = re.sub(r'\^(.*?)\^', r'|\1|', line)
    line = re.sub(r'(.*?)\^', r'\1|', line)
    if numCells > 0:
        # Add markdown table header seperator
        line = line + '| '
        i = 0
        while i < numCells:
            line = line + '--- | '
            i = i + 1
        line = line + '\n'
    # Convert table row - add spaces in cells
    line = re.sub(r'\|(.*?)\|', r'| \1 |', line)
    line = re.sub(r'(.*?)\|', r' \1 |', line)
    return line

def generate_packet_markdown(packet_data, markdown_lines):
    # Calculate number of bits and bytes in packet
    num_subpackets = len(packet_data['Subpackets'])
    num_bits = 0
    for subpacket in packet_data['Subpackets']:
        num_bits = num_bits + int(subpacket['SubpacketSize'])
    num_bytes = int(num_bits / 8)
    # Subpacket header
    markdown_lines.append('<table border="1px solid black" style="border-collapse: collapse"><tbody>\n')
    markdown_lines.append('<tr><td colspan="'+ str(num_bits+1) + '"><b>' + packet_data['Name'] + '</b></td></tr>\n')
    markdown_lines.append('<tr><td>Description</td><td colspan="'+ str(num_bits) + '">' + packet_data['Description'] + '</td></tr>\n')
    markdown_lines.append('<tr><td>Size</td><td colspan="'+ str(num_bits) + '">' + packet_data['Size'] + '</td></tr>\n')
    # Subpacket Format
    markdown_lines.append('<tr><td rowspan="3">Format</td>\n')
    # Subpacket byte numbers
    subpacket_index = 0
    while subpacket_index < num_bytes:
        markdown_lines.append('<td colspan="8"><center>'+ str(subpacket_index) +'</center></td>\n')
        subpacket_index = subpacket_index + 1
    markdown_lines.append('</tr>\n')
    # Subpacket bit numbers
    markdown_lines.append('<tr>\n')
    subpacket_index = num_bits - 1
    while subpacket_index >= 0:
        markdown_lines.append('<td><center>'+ str(subpacket_index % 8) +'</center></td>\n')
        subpacket_index = subpacket_index - 1
    markdown_lines.append('</tr>\n')
    # Subpacket byte descriptions
    markdown_lines.append('<tr>\n')
    for subpacket in packet_data['Subpackets']:
        subpacket_value = ''
        if 'SubpacketValue' in subpacket:
            subpacket_value = ' : ' + subpacket['SubpacketValue']
        markdown_lines.append('<td colspan="' + subpacket['SubpacketSize'] + '"><center>' + subpacket['SubpacketID'] + subpacket_value + '</center></td>\n')
    markdown_lines.append('</tr>\n')
    # Subpacket Details
    for subpacket in packet_data['Subpackets']:
        markdown_lines.append('<tr><td><b>' + subpacket['SubpacketID'] + '</b></td><td colspan="'+ str(num_bits) + '">' + subpacket['SubpacketDetails'] + '</td></tr>\n')    
    markdown_lines.append('</tbody></table>\n')

def convert_dokuwiki_to_markdown(file_path):
    with open(file_path, 'r') as file:
        lines = file.readlines()

    markdown_lines = []
    in_packet = False
    packet_data = {}
    num_subpackets = 0
    # First go through lines looking for special packet format
    for line in lines:
        if re.search(r'{{lvh_packet$', line):
            # start of packet
            in_packet = True
            packet_data = {}
            num_subpackets = 0
            continue
        elif re.search(r'^}}$', line):
            # packet is done, convert it to markdown
            in_packet = False
            generate_packet_markdown(packet_data, markdown_lines)
            continue
        elif in_packet:
            if '=' not in line:
                continue
            # Split the line into key and value
            key, value = line.split("=", 1)
            # Remove leading and trailing whitespace
            key = key.strip()
            value = value.strip()
            # Remove leading '|'
            key = key[1:].strip()
            # If the key is one of the specified keys, store the value in a dictionary
            if key == 'SubpacketID':
                num_subpackets = num_subpackets + 1
                if 'Subpackets' not in packet_data:
                    packet_data['Subpackets'] = []
                packet_data['Subpackets'].append({'SubpacketID': value})
            elif key in ['SubpacketValue', 'SubpacketSize', 'SubpacketDetails']:
                packet_data['Subpackets'][num_subpackets - 1][key] = value
            else:
                packet_data[key] = value
        else:
            # Convert tool tips
            line = re.sub(r'<WRAP tip>(.*) ////(.*)</WRAP>', '', line)
            line = re.sub(r'<WRAP tip>(.*) //(.+)//(.*)</WRAP>', r'\1 \n \2', line)
            line = re.sub(r'<WRAP tip>(.*)</WRAP>', '', line)
            # Convert headers
            line = re.sub(r'======(.*)======', r'# \1', line)
            line = re.sub(r'====(.*)====', r'# \1', line)
            line = re.sub(r'===(.*)===', r'## \1', line)
            # Convert italics
            line = re.sub(r'//(.*)//', r'_\1_', line)
            # Convert links and image links
            line = convert_dokuwiki_link(line)
            # Convert code blocks
            line = convert_cpp_code_block(line)
            # Convert tables
            line = convert_table(line)
            # Remove extra character sequences
            line = re.sub(r'----', '', line)
            line = re.sub(r'~~NOTOC~~', '', line)
            # Convert "\\" and "|" to newline
            line = line.replace('\\\\', '\n')
            #line = line.replace('|', '\n')
            markdown_lines.append(line)

    with open(file_path.replace('.txt', '.md'), 'w') as file:
        file.writelines(markdown_lines)

def main():
    path = sys.argv[1]
    if os.path.isfile(path):
        # Convert a single file
        print("Converting " + path + " to markdown...")
        convert_dokuwiki_to_markdown(path)
    elif os.path.isdir(path):
        # Convert all .txt files in the directory
        for file_name in os.listdir(path):
            if file_name.endswith('.txt'):
                file_path = os.path.join(path, file_name)
                print("Converting " + file_path + " to markdown...")
                convert_dokuwiki_to_markdown(file_path)
    else:
        print("Invalid file or directory path.")

if __name__ == "__main__":
    main()

