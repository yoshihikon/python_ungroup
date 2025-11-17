#!/usr/bin/env python3
"""
フォルダ内のサブフォルダにあるグループフォルダのファイルを上の階層に移動するスクリプト

使用方法:
    python ungroup_folders.py <target_folder>

説明:
    指定したフォルダ内のすべてのサブフォルダに対して、
    そのサブフォルダ内にあるフォルダ（グループ）の配下のファイルを
    1つ上の階層に移動し、グループフォルダを削除します。
"""

import argparse
import os
import shutil
from pathlib import Path


def ungroup_files(target_folder):
    """
    指定したフォルダ内のサブフォルダにあるグループフォルダを解除する

    Args:
        target_folder (str): 対象のフォルダパス
    """
    target_path = Path(target_folder)

    if not target_path.exists():
        print(f"エラー: フォルダが存在しません: {target_folder}")
        return

    if not target_path.is_dir():
        print(f"エラー: 指定されたパスはフォルダではありません: {target_folder}")
        return

    print(f"処理開始: {target_folder}")

    # target_folder内のすべてのサブフォルダを取得
    subfolders = [item for item in target_path.iterdir() if item.is_dir()]

    if not subfolders:
        print("サブフォルダが見つかりませんでした。")
        return

    # 各サブフォルダを処理
    for subfolder in subfolders:
        print(f"\n処理中: {subfolder.name}/")

        # サブフォルダ内のすべてのフォルダ（グループ）を取得
        group_folders = [item for item in subfolder.iterdir() if item.is_dir()]

        if not group_folders:
            print(f"  グループフォルダが見つかりませんでした。")
            continue

        # 各グループフォルダを処理
        for group_folder in group_folders:
            print(f"  グループフォルダ: {group_folder.name}/")

            # グループフォルダ内のすべてのアイテムを取得
            items = list(group_folder.iterdir())

            if not items:
                print(f"    空のフォルダです。削除します。")
                group_folder.rmdir()
                continue

            # ファイルとフォルダを移動
            moved_count = 0
            for item in items:
                destination = subfolder / item.name

                # 同名のファイル/フォルダが既に存在する場合の対処
                if destination.exists():
                    base_name = item.stem
                    extension = item.suffix
                    counter = 1

                    while destination.exists():
                        if item.is_file():
                            new_name = f"{base_name}_{counter}{extension}"
                        else:
                            new_name = f"{item.name}_{counter}"
                        destination = subfolder / new_name
                        counter += 1

                    print(f"    移動: {item.name} -> {destination.name} (リネーム)")
                else:
                    print(f"    移動: {item.name}")

                # ファイル/フォルダを移動
                shutil.move(str(item), str(destination))
                moved_count += 1

            # グループフォルダを削除
            try:
                group_folder.rmdir()
                print(f"    {moved_count}個のアイテムを移動し、フォルダを削除しました。")
            except OSError as e:
                print(f"    警告: フォルダの削除に失敗しました: {e}")

    print(f"\n処理完了")


def main():
    parser = argparse.ArgumentParser(
        description='フォルダ内のサブフォルダにあるグループフォルダのファイルを上の階層に移動します。',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
例:
    python ungroup_folders.py /path/to/target_folder

構造例:
    実行前:
        target_folder/
          subfolder1/
            group1/
              file1.txt
              file2.txt
            group2/
              file3.txt

    実行後:
        target_folder/
          subfolder1/
            file1.txt
            file2.txt
            file3.txt
        """
    )

    parser.add_argument(
        'target_folder',
        help='処理対象のフォルダパス'
    )

    args = parser.parse_args()

    ungroup_files(args.target_folder)


if __name__ == '__main__':
    main()
