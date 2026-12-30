#!/bin/bash
# Copies every photo this site uses from Wix into the photos folder, so the site does not need Wix.
# Run it once from Terminal:   bash get_photos.sh
# It is safe to run again. Photos that are already there are skipped.

cd "$(dirname "$0")" || exit 1
mkdir -p photos/small
MEDIA="https://static.wixstatic.com/media"
failed=0

get() {   # get <wix media id> <file name>
  if [ -s "photos/$2.jpg" ] && [ -s "photos/small/$2.jpg" ]; then echo "have  $2"; return; fi
  if curl -fsSL --retry 2 -o "photos/$2.jpg" "$MEDIA/$1/v1/fit/w_1600,h_1600,q_82/photo.jpg" \
  && curl -fsSL --retry 2 -o "photos/small/$2.jpg" "$MEDIA/$1/v1/fit/w_1000,h_1000,q_80/photo.jpg"; then
    echo "saved $2"
  else
    echo "FAILED $2"; failed=$((failed + 1)); rm -f "photos/$2.jpg" "photos/small/$2.jpg"
  fi
}

curl -fsSL --retry 2 -o photos/logo.png "$MEDIA/36740c_31d0704542584c329128ebfd96f5b7bf~mv2.png/v1/fit/w_240,h_240,q_90/logo.png" && echo "saved logo" || { echo "FAILED logo"; failed=$((failed + 1)); }
get "f930de_16871e255c5d480596a791fa103b14fb~mv2.png" "palouse-top"
get "f930de_2700735216d5443a8957846ecc57f601~mv2.png" "palouse-2"
get "f930de_9b2b11c5969b4e7e9afd84d091fd3325~mv2.png" "palouse-3"
get "f930de_47a7d48bd7314760a6d16e92653ae38a~mv2.png" "othello-top"
get "f930de_a176e4ab49544275a9053816e3fab719~mv2.png" "othello-2"
get "f930de_e4f86235298b41be8821776d346bee2e~mv2.png" "othello-3"
get "f930de_d5338b7187cd469ea36b4eab76875009~mv2.png" "kittitas-top"
get "f930de_7cf7e757ef6949b987d60b0760270731~mv2.png" "kittitas-2"
get "f930de_8a640f523e2645b9bd69d6cf05002038~mv2.png" "kittitas-3"
get "f930de_630c25b4637640a8addc59d05773d507~mv2.png" "thorp-top"
get "f930de_7e49f9b66a00434ea268d6ba8b804c78~mv2.png" "thorp-2"
get "f930de_17b3227a23544ab4ade91bd069406489~mv2.png" "thorp-3"
get "f930de_b0af888c92b74e1a9a476c7d8f7c2b9f~mv2.jpeg" "winlock-top"
get "f930de_d8402eadc83f4fc18946684fdd38122e~mv2.jpeg" "winlock-2"
get "f930de_24411d58ff0c4baebf86b3a444d24768~mv2.jpeg" "winlock-3"
get "f930de_13a69d82687e4434ae5313436223e136~mv2.jpeg" "castle-rock-top"
get "f930de_6a1c0ec5343c49eab7f796be7a8c7c7d~mv2.jpeg" "castle-rock-2"
get "f930de_438c2eabbcfe46c0933cd021ef10ed22~mv2.jpeg" "castle-rock-3"
get "36740c_f4897a4fa33d483fab902075d46e5cff~mv2.jpg" "tonasket-top"
get "36740c_3e42b523c58c4997a2484f4adfc5f06e~mv2.jpg" "tonasket-2"
get "36740c_a54484142a1a4f61bdd7b9fdb8f1a52f~mv2.png" "tonasket-3"
get "36740c_909ddc880cce485380bcaca6f77de0ef~mv2.jpg" "republic-top"
get "36740c_ce030909a45e4ec0b048dc754ca9e5bb~mv2.jpeg" "republic-2"
get "36740c_12b844959564499197092fafb1a9383f~mv2.jpeg" "republic-3"
get "36740c_87aef1fae38f4b7384e6dbc24816b2c4~mv2.jpg" "union-gap-top"
get "36740c_9789d4d4d9c9467b9d64547c4db90783~mv2.jpg" "union-gap-2"
get "36740c_2c8df25ec38a4c058324aea8a5810004~mv2.jpg" "union-gap-3"
get "36740c_57ef920f6bd1425aa630eb128f0d168c~mv2.jpg" "prosser-top"
get "36740c_748cdf5bf730450180149ec54efd1d58~mv2.jpg" "prosser-2"
get "36740c_1774e67eb6bb49339f558729981ebba1~mv2.jpg" "prosser-3"
get "f930de_b2fb0ab6d7884d74bdd0bed0ace157a4~mv2.jpg" "preston"
get "36740c_5ce51434a36c46e8a0fd37ff8a9ef0fb~mv2.png" "press-1"
get "36740c_032875c13469410298b8ee9a0b6e5f58~mv2.png" "press-2"
get "36740c_6a5e0a854f2246b1a528d1b744b30654~mv2.png" "press-3"
get "36740c_3ce9465114eb4c25b7d6271e81645a9f~mv2.jpg" "press-4"
get "36740c_40901494f4994327a268021db83968b8~mv2.jpg" "press-5"
get "36740c_0e268c16dec5465481c07446a1660861~mv2.png" "non-profit-1"
get "36740c_0e0b7bc6abdd43c1b713174535b634d0~mv2.png" "non-profit-2"
get "f930de_9deaefc8fb1e49de9e1cb43e7f757c9e~mv2.png" "craig-lawrence-1"
get "f930de_9be0659d22c74a3c962701952cbcb9bf~mv2.jpeg" "craig-lawrence-2"
get "f930de_230222b565334392b551218c38fa0109~mv2.png" "cecilia-poellein-buss-1"
get "36740c_08357d014c6d4ec59a7ecb67065737f0~mv2.jpg" "francine-peterson-1"

echo
echo "$(ls photos/*.jpg 2>/dev/null | wc -l | tr -d ' ') of 42 photos are in the photos folder. $failed failed."
